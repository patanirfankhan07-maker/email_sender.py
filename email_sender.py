import smtplib
from email.message import EmailMessage

# ---------------- USER INPUT ----------------
sender_email = input("Enter your email: ")
password = input("Enter your app password: ")

receiver_email = input("Enter receiver email: ")
subject = input("Enter subject: ")
message = input("Enter message: ")

# ---------------- EMAIL SETUP ----------------
email = EmailMessage()

email["From"] = sender_email
email["To"] = receiver_email
email["Subject"] = subject

email.set_content(message)

# ---------------- SEND EMAIL ----------------
try:

    server = smtplib.SMTP("smtp.gmail.com", 587)

    server.starttls()

    server.login(sender_email, password)

    server.send_message(email)

    server.quit()

    print("Email Sent Successfully")

except Exception as e:

    print("Error :", e)