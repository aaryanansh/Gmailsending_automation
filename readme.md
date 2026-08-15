# Gmail Agent

A Python-based Gmail automation project that uses the Gmail API to send emails to multiple recipients individually.

## Features

* Send emails using the Gmail API
* Send one email individually to multiple recipients
* OAuth 2.0 authentication with Google
* Store Gmail configuration in environment variables
* Keep credentials and tokens out of GitHub
* Support for future email personalization and AI integration

## Project Structure

```text
gmail_agent/
│
├── .venv/
├── credentials.json
├── token.json
├── .env
├── .env.example
├── credentials.example.json
├── .gitignore
├── send_test.py
└── README.md
```

## Requirements

* Python 3.12
* A Google account
* A Google Cloud project
* Gmail API enabled
* OAuth 2.0 Desktop application credentials

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/gmail_agent.git
cd gmail_agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment.

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib python-dotenv
```

## Google Cloud Setup

### 1. Create a Google Cloud project

Go to the Google Cloud Console:

https://console.cloud.google.com/

Create a new project.

### 2. Enable Gmail API

Open:

```text
APIs & Services
→ Library
→ Gmail API
→ Enable
```

### 3. Configure OAuth

Open Google Auth Platform and configure the OAuth application.

Create an OAuth client with:

```text
Application type: Desktop app
```

Download the OAuth client JSON file.

Rename it:

```text
credentials.json
```

Place it in the project root:

```text
gmail_agent/
└── credentials.json
```

Do not commit this file to GitHub.

## Environment Variables

Create a `.env` file:

```env
GMAIL_CREDENTIALS_FILE=credentials.json
GMAIL_TOKEN_FILE=token.json
EMAIL_SUBJECT=My Gmail API Test
```

A safe example file can be committed as `.env.example`:

```env
GMAIL_CREDENTIALS_FILE=credentials.json
GMAIL_TOKEN_FILE=token.json
EMAIL_SUBJECT=My Gmail API Test
```

Never put real API keys, OAuth secrets, or tokens in `.env.example`.

## Running the Application

Run:

```bash
python send_test.py
```

The first time the application runs, Google will open an authentication page.

Sign in with the Google account configured for the application and grant the requested Gmail permission.

After successful authentication, a `token.json` file will be created automatically.

The token should not be committed to GitHub.

## Sending to Multiple Recipients

The application can send the same email individually to multiple recipients.

Example:

```python
recipients = [
    "person1@example.com",
    "person2@example.com",
    "person3@example.com"
]

for recipient in recipients:
    send_email(
        service,
        recipient,
        subject,
        body
    )
```

Each recipient receives a separate email.

## Security

The following files contain sensitive information and must not be committed to GitHub:

```text
.env
credentials.json
token.json
```

The `.gitignore` file should contain:

```gitignore
.env
.env.*
!.env.example

credentials.json
token.json

.venv/
__pycache__/
*.py[cod]

.idea/

*.log

.DS_Store
Thumbs.db
```

If credentials are accidentally committed to GitHub, revoke or rotate the affected credentials immediately.

## Future Improvements

Planned improvements include:

* Read recipients from CSV files
* Read recipients from Google Sheets
* Personalized email templates
* Email delivery status tracking
* Failed-email retry handling
* Duplicate-email protection
* Scheduling
* AI-powered email personalization
* Email campaign management
* Sending statistics and reporting

## License

This project is for educational and personal automation purposes.

When sending emails to other people, comply with Gmail policies, applicable anti-spam laws, and the recipients' consent/preferences.
