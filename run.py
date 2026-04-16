import sys
import threading

from PyQt6.QtWidgets import QApplication

from overlay import Overlay
from audio.vad_stream import stream_audio
from speech.transcriber import transcribe
from translate.translator import translate


class App:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.window = Overlay()
        self.window.show()

    def run_audio(self):
        print("🔥 AUDIO PIPE STARTED")

        for audio in stream_audio():

            text = transcribe(audio)
            if not text.strip():
                continue

            translated = translate(text)

            print(f"🗣 {text}")
            print(f"🌐 {translated}")

            # обновляем UI
            self.window.update_text(translated)


    def run(self):
        # аудио в отдельный поток
        thread = threading.Thread(target=self.run_audio, daemon=True)
        thread.start()

        # UI loop (главный поток)
        sys.exit(self.app.exec())


if __name__ == "__main__":
    App().run()