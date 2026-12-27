"""Day 2: format the digest and email it. Use --dry-run to preview."""
import html
import os
import smtplib
import ssl
import sys
from datetime import date
from email.message import EmailMessage

from agent import collect_stories, make_digest


def format_email(digest):
    today = date.today().strftime("%B %d, %Y")
    text = f"Daily AI Intelligence Digest - {today}\n\n"
    page = ("<div style='font-family:Arial,sans-serif;max-width:640px'>"
            f"<h1 style='color:#1F3A93'>Daily AI Digest</h1><p>{today}</p>")
    for n, s in enumerate(digest, 1):
        text += f"{n}. {s['title']}\n{s['summary']}\nWhy: {s['why']}\n{s['url']}\n\n"
        # escape(): web text must never be trusted as HTML
        e = {k: html.escape(v) for k, v in s.items()}
        page += (f"<h3>{n}. <a href='{e['url']}'>{e['title']}</a></h3>"
                 f"<p>{e['summary']}</p><p><b>Why it matters:</b> {e['why']}</p>"
                 f"<p style='color:#777'>Source: {e['source']}</p>")
    page += "<p style='color:#777'>AI-written summaries. Check the source.</p></div>"
    return f"Daily AI Digest - {today}", text, page


def send_email(subject, text, page):
    sender = os.environ["EMAIL_ADDRESS"]
    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = sender
    message["To"] = os.getenv("EMAIL_TO") or sender
    message.set_content(text)
    message.add_alternative(page, subtype="html")
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp." + "gmail.com", 465, context=context, timeout=60) as smtp:
        smtp.login(sender, os.environ["EMAIL_APP_PASSWORD"].replace(" ", ""))
        smtp.send_message(message)


if __name__ == "__main__":
    subject, text, page = format_email(make_digest(collect_stories()))
    if "--dry-run" in sys.argv:
        with open("digest.html", "w", encoding="utf-8") as file:
            file.write(page)
        print(text + "Preview saved to digest.html (nothing sent).")
    else:
        send_email(subject, text, page)
        print("Digest sent.")
