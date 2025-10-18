from deepface import DeepFace
import cv2

def detect_face_emotion():
    cam = cv2.VideoCapture(0)
    ret, frame = cam.read()
    if not ret:
        cam.release()
        return "neutral"
    result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
    cam.release()
    return result[0]['dominant_emotion']
