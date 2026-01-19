import face_recognition
import os

KNOWN_DIR = "media/persons"

known_encodings = []
known_names = []

def load_known_faces():
    known_encodings.clear()
    known_names.clear()

    for file in os.listdir(KNOWN_DIR):
        path = os.path.join(KNOWN_DIR, file)
        image = face_recognition.load_image_file(path)
        encodings = face_recognition.face_encodings(image)

        if encodings:
            known_encodings.append(encodings[0])
            known_names.append(os.path.splitext(file)[0])
