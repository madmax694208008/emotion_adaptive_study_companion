import sounddevice as sd
import numpy as np
import tempfile
import soundfile as sf
from transformers import pipeline

DURATION = 3
SAMPLE_RATE = 16000

emotion_classifier = pipeline(
    "audio-classification",
    model="superb/hubert-base-superb-er",
    top_k=1
)


def detect_voice_emotion():
    audio = sd.rec(int(DURATION * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype='float32')
    sd.wait()
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        sf.write(tmp.name, audio, SAMPLE_RATE)
        try:
            result = emotion_classifier(tmp.name)
            return result[0]['label'].lower()
        except:
            return "neutral"
