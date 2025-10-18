def fuse_emotions(face, voice):
    if voice in ["fearful", "disgust", "angry"]:
        voice = "frustrated"
    if face in ["fearful", "disgust", "angry"]:
        face = "frustrated"

    if face == voice:
        return face
    if "happy" in [face, voice]:
        return "happy"
    if "frustrated" in [face, voice] or "sad" in [face, voice]:
        return "tired"
    return "neutral"

def display_emotion(emotion, current_level):
    if emotion == "happy":
        new_level = "hard" if current_level == "medium" else current_level
    elif emotion == "tired":
        new_level = "easy"
    else:
        new_level = current_level
    return new_level
