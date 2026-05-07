import smtplib
from email.message import EmailMessage
SENDER_EMAIL = "ayushdhaka147123@gmail.com"
APP_PASSWORD = "uffdcghbxcvdhavf"
def send_verification_email(receiver_email, token):

    verification_link = f"http://localhost:8501/?token={token}"

    msg = EmailMessage()
    msg["Subject"] = "Verify Your Healthcare Account"
    msg["From"] = SENDER_EMAIL
    msg["To"] = receiver_email

    msg.set_content(f"""
    Welcome to Healthcare AI Platform.

    Please click the link below to verify your email:

    {verification_link}

    If you did not register, ignore this email.
    """)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.send_message(msg)
print("EMAIL:", SENDER_EMAIL)
print("APP PASSWORD:", APP_PASSWORD)