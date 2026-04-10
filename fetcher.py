import imaplib
import email
from email.header import decode_header
import html2text
from typing import List, Dict

class EmailFetcher:
    def __init__(self, user, password, imap_server):
        self.user = user
        self.password = password
        self.imap_server = imap_server
        self.mail = None

    def connect(self):
        self.mail = imaplib.IMAP4_SSL(self.imap_server)
        self.mail.login(self.user, self.password)
        self.mail.select("inbox")

    def fetch_unread_emails(self, limit=10) -> List[Dict]:
        status, response = self.mail.search(None, 'UNSEEN')
        email_ids = response[0].split()
        
        # Take the last 'limit' emails
        latest_email_ids = email_ids[-limit:]
        
        emails = []
        for e_id in latest_email_ids:
            res, msg_data = self.mail.fetch(e_id, "(RFC822)")
            for response_part in msg_data:
                if isinstance(response_part, tuple):
                    msg = email.message_from_bytes(response_part[1])
                    
                    # Decode subject
                    subject, encoding = decode_header(msg["Subject"])[0]
                    if isinstance(subject, bytes):
                        subject = subject.decode(encoding if encoding else "utf-8", errors='replace')
                    
                    # Decode From
                    from_header = msg.get("From")
                    if from_header:
                        from_, encoding = decode_header(from_header)[0]
                        if isinstance(from_, bytes):
                            from_ = from_.decode(encoding if encoding else "utf-8", errors='replace')
                    else:
                        from_ = "Unknown Sender"
                    
                    body = self._get_email_body(msg)
                    
                    emails.append({
                        "id": e_id.decode(errors='replace'),
                        "from": from_,
                        "subject": subject,
                        "body": body[:2000]  # Truncate to avoid huge inputs
                    })
        return emails

    def _get_email_body(self, msg):
        if msg.is_multipart():
            for part in msg.walk():
                content_type = part.get_content_type()
                content_disposition = str(part.get("Content-Disposition"))
                if content_type == "text/plain" and "attachment" not in content_disposition:
                    payload = part.get_payload(decode=True)
                    return payload.decode(errors='replace') if payload else ""
                elif content_type == "text/html" and "attachment" not in content_disposition:
                    # If html only, convert to text
                    payload = part.get_payload(decode=True)
                    if payload:
                        html = payload.decode(errors='replace')
                        h = html2text.HTML2Text()
                        h.ignore_links = True
                        return h.handle(html)
        else:
            payload = msg.get_payload(decode=True)
            return payload.decode(errors='replace') if payload else ""
        return ""

    def close(self):
        if self.mail:
            self.mail.logout()
