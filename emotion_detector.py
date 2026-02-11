import cv2
import mediapipe as mp

mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh()

def analyze_confidence():

    cap = cv2.VideoCapture(0)
    confidence_score = 0

    for i in range(50):
        ret, frame = cap.read()
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(rgb)

        if results.multi_face_landmarks:
            confidence_score += 1

    cap.release()
    return (confidence_score / 50) * 100