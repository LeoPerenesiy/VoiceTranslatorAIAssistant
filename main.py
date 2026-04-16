from audio.record import record_audio
from speech.transcriber import transcribe
from translate.translator import translate

def main():
    while True:
        audio = record_audio()

        text = transcribe(audio)
        if not text.strip():
            continue

        translated = translate(text)

        print(f"\n🗣 {text}")
        print(f"🌐 {translated}\n")

if __name__ == "__main__":
    main()