import os
import base64
from email.message import EmailMessage

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


SCOPES = ["https://www.googleapis.com/auth/gmail.send"]


def get_gmail_service():
    creds = None


    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file(
            "token.json",
            SCOPES
        )


    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES
            )
            creds = flow.run_local_server(port=0)


        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)


def send_email(service, recipient, subject, body):
    message = EmailMessage()

    message["To"] = recipient
    message["Subject"] = subject

    message.set_content(body)

    encoded_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    result = service.users().messages().send(
        userId="me",
        body={"raw": encoded_message}
    ).execute()

    return result


if __name__ == "__main__":

    service = get_gmail_service()

    recipients = [
        "aryanansh26@gmail.com",
        "aryanansh05@gamil.com",
        "ansh.aryan528@gmail.com",
        "25bcs13077@cuchd.in"
    ]

    subject = "My first Gmail API test"

    body = """Hello!

    This is my first email sent using Python and the Gmail API.

    It works!
    """

    for recipient in recipients:
        try:
            result = send_email(
                service,
                recipient,
                subject,
                body
            )

            print(f"Email sent successfully to {recipient}")
            print("Message ID:", result["id"])

        except Exception as e:
            print(f"Failed to send to {recipient}: {e}")