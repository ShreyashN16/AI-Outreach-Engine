import yagmail
from app.config import EMAIL_USER, EMAIL_PASS

yag = yagmail.SMTP(EMAIL_USER, EMAIL_PASS)

def send_email(to, cc, subject, body):

    yag.send(
        to=to,
        cc=cc,
        subject=subject,
        contents=[body],   # HTML is passed here
    )

    print("Email sent successfully")