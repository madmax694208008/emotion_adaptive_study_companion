# 🎓 Emotion-Adaptive Study Companion (Hybrid Version)

An AI tutor that detects your face + voice emotions and adapts quiz questions in real time.

## Features
- Webcam emotion detection (DeepFace)
- Voice emotion detection (SpeechBrain Wav2Vec2)
- Adaptive question difficulty
- Hybrid question system: local CSV + AI-generated questions every 5 questions

## Setup
1. Clone or extract folder
2. Install dependencies:
   pip install -r requirements.txt
3. Set environment variable for OpenAI API if AI generation is enabled:
   export OPENAI_API_KEY="your_key"

## Run
streamlit run app.py

Allow webcam + microphone access.

## Notes
- Local CSV contains default questions.
- Every 5 questions, a new AI-generated question is fetched if API is configured.
