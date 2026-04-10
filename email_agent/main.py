import os
import certifi

# IMPORTANT: Fix for SSL Certificate issues on macOS 
# These must be set BEFORE importing Gemini/gRPC libraries
os.environ['SSL_CERT_FILE'] = certifi.where()
os.environ['GRPC_DEFAULT_SSL_ROOTS_FILE_PATH'] = certifi.where()

from dotenv import load_dotenv
from fetcher import EmailFetcher
from processor import EmailProcessor
from reporter import EmailReporter

def main():
    # Load environment variables
    load_dotenv()
    
    email_user = os.getenv("EMAIL_USER")
    email_pass = os.getenv("EMAIL_PASS")
    imap_server = os.getenv("IMAP_SERVER")
    smtp_server = os.getenv("SMTP_SERVER")
    smtp_port = int(os.getenv("SMTP_PORT", 465))
    gemini_key = os.getenv("GEMINI_API_KEY")
    report_recipient = os.getenv("REPORT_RECIPIENT")

    if not all([email_user, email_pass, imap_server, gemini_key, report_recipient]):
        print("Error: Missing environment variables. Please check your .env file.")
        return

    print("--- 📧 Connecting to Email Server ---")
    fetcher = EmailFetcher(email_user, email_pass, imap_server)
    try:
        fetcher.connect()
        print("--- 📥 Fetching Unread Emails ---")
        emails = fetcher.fetch_unread_emails(limit=5)
        
        if not emails:
            print("No new unread emails.")
            return

        print(f"Found {len(emails)} unread emails.")
        
        print("--- 🤖 Processing with Gemini AI ---")
        processor = EmailProcessor(gemini_key)
        processed = processor.process_emails(emails)
        
        print("--- 📝 Generating Overall Summary ---")
        overall_summary = processor.generate_overall_summary(processed)
        
        print("--- 📤 Sending/Printing Report ---")
        reporter = EmailReporter(email_user, email_pass, smtp_server, smtp_port)
        
        # Print to terminal
        reporter.print_report(overall_summary)
        
        # Send via email
        success = reporter.send_report(report_recipient, overall_summary)
        if success:
            print(f"Report sent successfully to {report_recipient}!")
        else:
            print("Failed to send report email.")

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        fetcher.close()

if __name__ == "__main__":
    main()
