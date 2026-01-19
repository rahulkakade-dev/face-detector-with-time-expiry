# Django Live Face Recognition & Time Tracker

This Django project allows you to:

- Recognize faces in real-time using a webcam.
- Match against known faces stored in the system.
- Capture new persons directly from the camera.
- Track allowed time per person.
- Show countdown timer above their face in the live feed.
- Highlight expired time with red boxes and negative time.
- Manage person details (name, mobile, allowed time, photo).

---

## Features

- **Live Camera Feed**
  - Recognizes multiple faces simultaneously.
  - Displays bounding boxes with name and time left.
  - Green box → time remaining.
  - Red box → time expired.

- **Add New Persons**
  - Capture directly from the live webcam.
  - Enter name, mobile, and allowed time.
  - Automatically saved with timestamp.

- **Person List**
  - Shows all added persons.
  - Tracks remaining time.
  - Displays expired users.

- **Time Tracking**
  - Remaining time updated in real-time.
  - Expired time displayed as negative.
  - Visual cue via colored boxes.

---

## Requirements

- Python 3.10 or 3.11
- Django 4.x
- face_recognition
- dlib
- OpenCV (opencv-python)
- Pillow
- CMake (system)
- Visual C++ Build Tools (Windows)

---

## Installation

1. **Clone the repository**

```bash
git clone <your-repo-url>
cd <project-folder>
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / macOS
source venv/bin/activate
```

```bash
python -m pip install --upgrade pip
python -m pip install django opencv-python pillow
python -m pip install cmake
python -m pip install dlib
python -m pip install face_recognition
```
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
http://127.0.0.1:8000/
```
## Usage

**Live Camera Feed**

Open / URL

Camera feed starts automatically

Recognized faces show name and remaining time

Green box → active time

Red box → expired time

Add New Person

Open /capture/ URL

Live camera appears

Click Capture, enter name, mobile, allowed time → Save

Person is now in the system and recognizable

Person List

Open /list/ URL

Shows all persons with remaining time and status

```bash
facerec/
├─ recognizer/
│  ├─ camera.py          # Video streaming & face recognition
│  ├─ face_service.py    # Loads known faces
│  ├─ models.py          # PersonLog model
│  ├─ forms.py           # Add person form
│  ├─ views.py           # Video feed & capture
│  ├─ templates/
│  │  ├─ camera.html
│  │  ├─ capture.html
│  │  └─ person_list.html
├─ known_faces/          # Stored known face images
├─ media/                # Captured photos
├─ manage.py
```