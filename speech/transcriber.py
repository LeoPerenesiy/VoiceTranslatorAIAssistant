from faster_whisper import WhisperModel
from config import MODEL_SIZE

model = WhisperModel(MODEL_SIZE, compute_type="int8")

def transcribe(audio):
    segments, _ = model.transcribe(audio)
    return " ".join([seg.text for seg in segments])