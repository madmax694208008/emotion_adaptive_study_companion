import streamlit as st
from modules.face_emotion import detect_face_emotion
from modules.voice_emotion import detect_voice_emotion
from modules.adaptive_engine import get_next_question
from modules.utils import fuse_emotions, display_emotion

st.set_page_config(page_title="Emotion-Adaptive Study Companion", layout="wide")

st.title("🎓 Emotion-Adaptive Study Companion")
st.markdown("AI tutor that adapts study questions based on your emotions 🎭")

if 'current_level' not in st.session_state:
    st.session_state.current_level = 'medium'
if 'question_index' not in st.session_state:
    st.session_state.question_index = 0
if 'asked_count' not in st.session_state:
    st.session_state.asked_count = 0

col1, col2 = st.columns(2)

with col1:
    st.subheader("😊 Webcam Emotion Detection")
    if st.button("Detect Face Emotion"):
        face_emotion = detect_face_emotion()
        st.session_state.face_emotion = face_emotion
        st.write(f"Detected Face Emotion: **{face_emotion}**")

with col2:
    st.subheader("🎤 Voice Emotion Detection")
    if st.button("Detect Voice Emotion"):
        voice_emotion = detect_voice_emotion()
        st.session_state.voice_emotion = voice_emotion
        st.write(f"Detected Voice Emotion: **{voice_emotion}**")

if st.button("Combine Emotions and Continue"):
    face = st.session_state.get('face_emotion', 'neutral')
    voice = st.session_state.get('voice_emotion', 'neutral')
    dominant_emotion = fuse_emotions(face, voice)
    st.session_state.current_level = display_emotion(dominant_emotion, st.session_state.current_level)
    st.success(f"Dominant Emotion: {dominant_emotion}")

# Get next question (hybrid: local + generated)
question, answer = get_next_question(
    st.session_state.current_level,
    st.session_state.question_index,
    st.session_state.asked_count
)
st.markdown(f"### ❓ {question}")
user_ans = st.text_input("Your Answer:")
if st.button("Submit Answer"):
    if user_ans.lower().strip() == answer.lower():
        st.success("✅ Correct!")
    else:
        st.error(f"❌ Incorrect. Correct Answer: {answer}")
    st.session_state.question_index += 1
    st.session_state.asked_count += 1
