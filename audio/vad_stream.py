import sounddevice as sd
import numpy as np
import queue

SAMPLERATE = 16000
FRAME_SIZE = int(SAMPLERATE * 0.03)  # 30ms frames

q = queue.Queue()
buffer = []

silence_counter = 0
SILENCE_LIMIT = 20  # ~1 сек


def callback(indata, frames, time, status):
    q.put(indata.copy())


def stream_audio():
    global buffer, silence_counter

    with sd.InputStream(
        samplerate=SAMPLERATE,
        channels=1,
        dtype="int16",
        blocksize=FRAME_SIZE,
        callback=callback
    ):
        print("🎤 Listening realtime...")

        while True:
            frame = q.get().flatten().astype(np.int16)

            energy = np.abs(frame).mean()

            if energy > 300:
                buffer.append(frame)
                silence_counter = 0
            else:
                silence_counter += 1

            if buffer and silence_counter > SILENCE_LIMIT:
                audio = np.concatenate(buffer).astype(np.float32)
                audio = audio / 32768.0

                buffer = []
                silence_counter = 0

                yield audio