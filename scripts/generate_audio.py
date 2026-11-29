import asyncio, json, re, hashlib
from pathlib import Path
import edge_tts

VOICES = {"female":"en-US-JennyNeural","male":"en-US-GuyNeural","british":"en-GB-RyanNeural"}
async def main():
    for item in json.loads(Path("data.json").read_text()):
        parts = [s.strip() for s in re.findall(r'[^.!?]+[.!?]+(?:["”’]+)?|[^.!?]+$', item["text"]) if s.strip()]
        for style, voice in VOICES.items():
            for i, sentence in enumerate(parts):
                key = hashlib.sha256(sentence.encode()).hexdigest()[:16]
                path = Path("audio") / style / (key + ".mp3")
                if path.exists() and path.stat().st_size > 0:
                    continue
                path.parent.mkdir(parents=True, exist_ok=True)
                temp = path.with_suffix(".tmp")
                for attempt in range(3):
                    try:
                        await edge_tts.Communicate(sentence, voice).save(str(temp))
                        temp.replace(path)
                        break
                    except Exception:
                        temp.unlink(missing_ok=True)
                        if attempt == 2:
                            raise
                        await asyncio.sleep(2 ** attempt)
if __name__ == "__main__":
    asyncio.run(main())
