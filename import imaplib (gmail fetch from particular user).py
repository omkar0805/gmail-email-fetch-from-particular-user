import imaplib
import email
from email.header import decode_header

# ===== User credentials =====
username = "sandysaadsandysaad@gmail.com"       # your Gmail address
password = "ztju svew asyj ljlc"          # 16-character App Password
imap_url = "imap.gmail.com"

# ===== Connect to Gmail IMAP server =====
mail = imaplib.IMAP4_SSL(imap_url)

# Login
mail.login(username, password)
print("✅ Logged in successfully!")

# Select mailbox (Inbox)
mail.select("inbox")

# ===== Search for emails from a specific sender =====
sender_email = "frincysuresh@gmail.com"    # change this to the sender you want
status, messages = mail.search(None, f'FROM "{sender_email}"')

email_ids = messages[0].split()
print(f"📨 Found {len(email_ids)} emails from {sender_email}\n")

# ===== Fetch and display recent emails =====
for num in email_ids[-5:]:   # show last 5 emails
    status, msg_data = mail.fetch(num, "(RFC822)")
    for response_part in msg_data:
        if isinstance(response_part, tuple):
            msg = email.message_from_bytes(response_part[1])
            
            # Decode subject line
            subject, encoding = decode_header(msg["Subject"])[0]
            if isinstance(subject, bytes):
                subject = subject.decode(encoding if encoding else "utf-8")

                
            
            # From
            from_ = msg.get("From")
            print("📧 From:", from_)
            print("📜 Subject:", subject)
            
            # Extract email body
            if msg.is_multipart():
                for part in msg.walk():
                    content_type = part.get_content_type()
                    content_disposition = str(part.get("Content-Disposition"))
                    if content_type == "text/plain" and "attachment" not in content_disposition:
                        body = part.get_payload(decode=True).decode()
                        print("\n✉️ Message:\n", body.strip())
                        break
            else:
                body = msg.get_payload(decode=True).decode()
                print("\n✉️ Message:\n", body.strip())
            
            print("-" * 60)

# Close connection
mail.logout()
print("✅ Logout successful!")
