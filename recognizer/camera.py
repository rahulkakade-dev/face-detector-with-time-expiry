import cv2
import face_recognition
from .face_service import known_encodings, known_names, load_known_faces
from datetime import timedelta
from django.utils import timezone
from .models import PersonLog

import django
django.setup()


def get_time_status(name):
    """
    Returns:
        person: PersonLog instance
        remaining_seconds: int (can be negative if expired)
        expire_time: datetime
    """
    try:
        person = PersonLog.objects.filter(name=name).latest("created_at")
    except PersonLog.DoesNotExist:
        return None, None, None

    now = timezone.now()
    expire_time = person.created_at + timedelta(minutes=person.allowed_minutes)

    remaining_seconds = int((expire_time - now).total_seconds())

    return person, remaining_seconds, expire_time


class VideoCamera:
    def __init__(self):
        self.video = cv2.VideoCapture(0)
        load_known_faces()

    def __del__(self):
        self.video.release()

    def get_frame(self):
        success, frame = self.video.read()
        if not success:
            return None

        # Resize for performance (optional)
        # frame = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Detect faces
        locations = face_recognition.face_locations(rgb)
        encodings = face_recognition.face_encodings(rgb, locations)

        for (top, right, bottom, left), encoding in zip(locations, encodings):
            matches = face_recognition.compare_faces(known_encodings, encoding)
            name = "Unknown"

            if True in matches:
                index = matches.index(True)
                name = known_names[index]

            color = (0, 255, 0)  # default green
            time_label = ""

            if name != "Unknown":
                person, remaining, _ = get_time_status(name)

                if remaining is not None:
                    mins = abs(remaining) // 60
                    secs = abs(remaining) % 60

                    if remaining >= 0:
                        time_label = f"{mins:02d}:{secs:02d} left"
                        color = (0, 255, 0)  # green
                    else:
                        time_label = f"-{mins:02d}:{secs:02d} expired"
                        color = (0, 0, 255)  # red

            # Draw rectangle around face
            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)

            # Draw label background (bigger for two lines)
            cv2.rectangle(frame, (left, top - 50), (right, top), color, -1)

            # Draw Name (top line)
            cv2.putText(frame, name, (left + 5, top - 28),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

            # Draw Time (bottom line)
            if time_label:
                cv2.putText(frame, time_label, (left + 5, top - 8),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

        # Encode frame as JPEG
        _, jpeg = cv2.imencode('.jpg', frame)
        return jpeg.tobytes()
