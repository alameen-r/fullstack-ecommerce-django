import resend
from django.conf import settings

def send_email(to_email, subject, html):
    resend.api_key = settings.RESEND_API_KEY
    
    params = {
        "from": settings.FROM_EMAIL,
        "to": [to_email],
        "subject": subject,
        "html": html,
    }

    try:
        resend.Emails.send(params)
        return True
    except Exception as e:
        print("Email send failed:", e)
        return False
