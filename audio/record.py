import sounddevice as sd
import numpy as np
from config import SAMPLERATE, DURATION

def record_audio():
    print("🎤 Listening...")
    audio = sd.rec(int(DURATION * SAMPLERATE), samplerate=SAMPLERATE, channels=1, dtype='float32')
    sd.wait()
    return audio.flatten()