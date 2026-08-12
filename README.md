# Face Recognition Attendance System

A Python-based face recognition attendance system that captures student faces, trains a recognition model, recognizes registered students, and records attendance.

## Features

- Face image capture
- Face model training
- Face recognition
- Automatic attendance recording
- Camera checking
- Optional attendance email reporting

## Main Files

- `main.py` — main application
- `Capture_Image.py` — captures face images
- `Train_Image.py` — trains the recognition model
- `Recognize.py` — recognizes faces and records attendance
- `check_camera.py` — camera check
- `automail.py` — optional email report
- `haarcascade_frontalface_default.xml` — face detection classifier

## Installation

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

On Windows:

```bash
venv\Scripts\activate
```

## Run

```bash
python main.py
```

## Data and Privacy

Real student details, face images, attendance records, and the trained recognition model are intentionally not included in this repository. The application generates these files when it is used.

Do not commit real biometric data or personal information to a public repository.

## Email

The email feature reads credentials from environment variables:

```text
ATTENDANCE_SENDER_EMAIL
ATTENDANCE_SENDER_PASSWORD
ATTENDANCE_RECEIVER_EMAIL
```

Never hard-code or commit email passwords.
