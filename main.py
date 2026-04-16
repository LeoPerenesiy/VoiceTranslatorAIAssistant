from audio.vad_stream import stream_audio
from speech.transcriber import transcribe
from translate.translator import translate

def main():
    print("🔥 REALTIME MODE STARTED")

    for audio in stream_audio():

        print("🧠 Processing phrase...")

        text = transcribe(audio)

        if not text.strip():
            continue

        translated = translate(text)

        print("\n" + "─" * 40)
        print(f"🗣 {text}")
        print(f"🌐 {translated}")
        print("─" * 40 + "\n")


if __name__ == "__main__":
    main()