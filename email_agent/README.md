# AI Email Agent 📧🤖

A simple yet powerful tool that fetches your unread emails, summarizes them, categorizes them using Google's Gemini AI, and sends you a clean intelligence report.

## Features
- **Smart Summarization**: Get the gist of every email in 1-2 sentences.
- **Categorization**: Automatically labels emails as Work, Personal, Newsletter, etc.
- **Urgency Detection**: Highlights important items in a daily digest.
- **Email Delivery**: Receives the final report directly in your inbox.

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment Variables**:
   Copy `.env.example` to `.env` and fill in your details:
   - `EMAIL_USER`: Your email address.
   - `EMAIL_PASS`: Your email "App Password" (Critical for Gmail/Outlook).
   - `GEMINI_API_KEY`: Your key from [Google AI Studio](https://aistudio.google.com/).

3. **Run the Agent**:
   ```bash
   python main.py
   ```

## Note for Gmail Users
To use this with Gmail, you MUST:
1. Enable 2-Step Verification.
2. Generate an **App Password** from your Google Account settings and use that as `EMAIL_PASS`.
3. Ensure IMAP is enabled in your Gmail settings.
