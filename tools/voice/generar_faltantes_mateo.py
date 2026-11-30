# -*- coding: utf-8 -*-
"""Genera en la voz de Mateo los IDs que hoy caen al audio compartido de Lucia.

Solo toma IDs con texto real (no marcadores true/false/none/item-N).
Salida: content/i18n/es-UY/voices/consultor/audio/<id>.mp3
"""
import base64, json, subprocess, sys, tempfile, time, urllib.error, urllib.request
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(r"C:\Users\germa\Desktop\Dale-Completo")
BASE = ROOT / "content/i18n/es-UY"
ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/interactions"
MODEL = "gemini-3.8-flash-lite-tts"
VOICE = "es-419-commercial-10"
STYLE = ("Voz adulta y natural, como una persona real explicando algo con calma. "
         "Acento rioplatense uruguayo con she\u00edsmo marcado: la \u00abll\u00bb y la \u00aby\u00bb suenan como \u00absh\u00bb. "
         "Ritmo normal, sin alargar las vocales ni exagerar la alegr\u00eda.")

def api_key():
    return (Path.home() / "Desktop" / "api_key_gemini.txt").read_text(encoding="utf-8").strip()

CAT = json.loads((BASE / "audio_voices.json").read_text(encoding="utf-8"))["voices"]
SPEECH = json.loads((BASE / "speech_texts.json").read_text(encoding="utf-8"))
TEXTS = json.loads((BASE / "texts.json").read_text(encoding="utf-8"))
L = CAT["primary"]["audios"]
faltan = sorted(t for t, v in L.items() if not str(v).startswith("../voices/asesora/"))

MARCADOR = {"true", "false", "none", ""}
def es_texto_real(tid):
    t = (SPEECH.get(tid) or TEXTS.get(tid) or "").strip()
    if t.lower() in MARCADOR: return False
    if t.lower().startswith("item-"): return False
    return True

ids = [t for t in faltan if es_texto_real(t)]
print("faltantes totales:", len(faltan), "| con texto real:", len(ids), flush=True)

def synth(texto, dest, key, intentos=6):
    body = {"model": MODEL,
            "input": [{"type": "user_input", "content": [{"type": "text", "text": texto,
                      "annotations": [{"type": "speech_metadata", "style": STYLE}]}]}],
            "response_format": {"type": "audio"},
            "generation_config": {"speech_config": [{"voice": VOICE}]}}
    data = json.dumps(body).encode("utf-8")
    for n in range(intentos):
        req = urllib.request.Request(ENDPOINT, data=data,
              headers={"x-goog-api-key": key, "Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                resp = json.loads(r.read().decode("utf-8"))
            for step in resp.get("steps", []):
                if step.get("type") == "model_output":
                    for c in step.get("content", []):
                        if c.get("type") == "audio":
                            dest.write_bytes(base64.b64decode(c["data"]))
                            return True
            raise RuntimeError("sin audio")
        except urllib.error.HTTPError as e:
            detalle = e.read().decode("utf-8", "replace")
            if e.code == 429:
                espera = 35 + n * 20
                print(f"    429, espero {espera}s", flush=True)
                time.sleep(espera); continue
            print(f"    HTTP {e.code}: {detalle[:200]}", flush=True)
            return False
        except Exception as e:
            print(f"    error {type(e).__name__}", flush=True)
            time.sleep(10)
    return False

def normalizar(src, dest):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src),
                    "-af", "loudnorm=I=-27.5:TP=-2:LRA=7",
                    "-ar", "24000", "-ac", "1", "-codec:a", "libmp3lame", "-b:a", "96k",
                    str(dest)], check=True)

key = api_key()
dest_dir = BASE / "voices" / "consultor" / "audio"
dest_dir.mkdir(parents=True, exist_ok=True)
fallos = []
t0 = time.time()
with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    for k, tid in enumerate(ids, 1):
        mp3 = dest_dir / f"{tid}.mp3"
        if mp3.exists() and mp3.stat().st_size > 2000:
            continue
        texto = SPEECH.get(tid) or TEXTS.get(tid)
        raw = tmp / f"{tid}.raw"
        if not synth(texto, raw, key):
            fallos.append(tid); continue
        normalizar(raw, mp3)
        try: raw.unlink()
        except OSError: pass
        print(f"[{k}/{len(ids)}] {tid} {mp3.stat().st_size//1024}KB", flush=True)
        time.sleep(6.0)
print("FIN", round((time.time()-t0)/60,1), "min | fallos:", fallos, flush=True)
