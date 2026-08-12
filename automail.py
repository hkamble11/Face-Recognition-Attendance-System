import os
import datetime
import tkinter.messagebox
import yagmail

SENDER_EMAIL = os.getenv("ATTENDANCE_SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("ATTENDANCE_SENDER_PASSWORD")
RECEIVER_EMAIL = os.getenv("ATTENDANCE_RECEIVER_EMAIL")

if not all([SENDER_EMAIL, SENDER_PASSWORD, RECEIVER_EMAIL]):
    raise RuntimeError(
        "Set ATTENDANCE_SENDER_EMAIL, ATTENDANCE_SENDER_PASSWORD, "
        "and ATTENDANCE_RECEIVER_EMAIL before using email."
    )

path = "Attendance"
files = sorted(os.listdir(path), key=lambda f: os.path.getmtime(os.path.join(path, f)))
if not files:
    raise FileNotFoundError("No attendance report found.")

filename = files[-1]
date = datetime.date.today().strftime("%B %d, %Y")
subject = "Attendance Report for " + date
body = "Today's Attendance Report From Face Recognition Attendance System"

yag = yagmail.SMTP(SENDER_EMAIL, SENDER_PASSWORD)
yag.send(
    to=RECEIVER_EMAIL,
    subject=subject,
    contents=body,
    attachments=os.path.join(path, filename),
)

tkinter.messagebox.showinfo("Mail", "Email Sent Successfully!")
print("Email Sent!")
