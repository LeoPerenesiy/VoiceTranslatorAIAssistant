import sounddevice as sd
from config import SAMPLERATE, DURATION

def record_audio():
    print("🎤 Listening...")

    audio = sd.rec(
        int(DURATION * SAMPLERATE),
        samplerate=SAMPLERATE,
        channels=1,
        dtype='float32'
    )
    sd.wait()

    audio = audio.flatten()

    # 🔥 FIX 1: del silence/trash
    if abs(audio).mean() < 0.001:
        return None

    # 🔥 FIX 2: normalization
    audio = audio / (abs(audio).max() + 1e-8)

    return audio