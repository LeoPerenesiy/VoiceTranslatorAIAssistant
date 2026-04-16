from audio.vad_stream import stream_audio
from speech.transcriber import transcribe
from translate.translator import translate
from overlay import window, app

def main():
    print("🔥 REALTIME MODE STARTED")

    for audio in stream_audio():

        print("🧠 Processing phrase...")

        text = transcribe(audio)

        if not text.strip():
            continue

        translated = translate(text)
        window.update_text(translated)
        app.processEvents()

        # 🔥 TERMINAL OUTPUT
        print("\n" + "─" * 40)
        print(f"🗣 {text}")
        print(f"🌐 {translated}")
        print("─" * 40 + "\n")

        # 🪟 OVERLAY OUTPUT
        window.update_text(translated)
        app.processEvents()

if __name__ == "__main__":
    main()