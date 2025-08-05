import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from jinja2 import Environment, FileSystemLoader
from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

EMAIL_HOST = os.getenv('EMAIL_HOST')
EMAIL_HOST_USER = os.getenv('EMAIL_HOST_USER')
EMAIL_HOST_PASSWORD = os.getenv('EMAIL_HOST_PASSWORD')
EMAIL_PORT = os.getenv('EMAIL_PORT')
EMAIL_USE_TLS = os.getenv('EMAIL_USE_TLS')
EMAIL_FROM = os.getenv('DEFAULT_FROM_EMAIL')

template_dir = Path(__file__).parent / "templates"
env = Environment(loader=FileSystemLoader(str(template_dir)))


def open_ticket_email(to_email: str, user_name: str, ticket_id: str):
    subject = f"You opened a ticket: #{ticket_id}"
    
    template = env.get_template("emails/ticket_open.html")
    html_content = template.render(
        user_name=user_name,
        ticket_id=ticket_id,
    )
    
    msg = MIMEMultipart("alternative")
    msg['Subject'] = subject
    msg['From'] = EMAIL_FROM
    msg['To'] = to_email
    
    msg.attach(MIMEText(html_content, "html"))
    
    try:
        with smtplib.SMTP(EMAIL_HOST, EMAIL_PORT) as server:
            server.starttls()
            server.login(EMAIL_HOST_USER, EMAIL_HOST_PASSWORD)
            server.sendmail(EMAIL_FROM, to_email, msg.as_string())
        return True
    except Exception as e:
        print(f'Email failed: {e}')
        return False
    
    
def send_ticket_reply_email(to_email: str, user_name: str, ticket_id: str, frontend_url: str):
    subject = f"Response to your current open ticket #{ticket_id}"
    
    template = env.get_template("emails/ticket_reply.html")
    html_content = template.render(
        user_name=user_name,
        ticket_id=ticket_id,
        frontend_url=frontend_url
    )
    
    msg = MIMEMultipart("alternative")
    msg['Subject'] = subject
    msg['From'] = EMAIL_FROM
    msg['To'] = to_email
    
    msg.attach(MIMEText(html_content, "html"))
    
    try:
        with smtplib.SMTP(EMAIL_HOST, EMAIL_PORT) as server:
            server.starttls()
            server.login(EMAIL_HOST_USER, EMAIL_HOST_PASSWORD)
            server.sendmail(EMAIL_FROM, to_email, msg.as_string())
        return True
    except Exception as e:
        print(f'Email failed: {e}')
        return False
    
    