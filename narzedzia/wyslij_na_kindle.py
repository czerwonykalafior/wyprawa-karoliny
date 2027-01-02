"""Wysyła plik EPUB mailem na adres Send-to-Kindle."""

import os
import smtplib
import sys
from email.message import EmailMessage
from pathlib import Path

WYMAGANE = ("KINDLE_EMAIL", "SMTP_USER", "SMTP_PASSWORD")


def main() -> None:
    brakuje = [nazwa for nazwa in WYMAGANE if not os.environ.get(nazwa)]
    if brakuje:
        # Bez konfiguracji poczty zostaje sam EPUB do pobrania i ręcznej wysyłki.
        print(f"::notice::Nie wysłano na Kindle, brak sekretów: {', '.join(brakuje)}")
        return

    plik = Path(sys.argv[1])
    nadawca = os.environ["SMTP_USER"].strip()

    mail = EmailMessage()
    mail["From"] = nadawca
    mail["To"] = os.environ["KINDLE_EMAIL"].strip()
    mail["Subject"] = "Wyprawa Karoliny do Japonii"
    mail.set_content("Nowa wersja książki w załączniku.")
    mail.add_attachment(
        plik.read_bytes(), maintype="application", subtype="epub+zip", filename=plik.name
    )

    host = os.environ.get("SMTP_HOST") or "smtp.gmail.com"
    with smtplib.SMTP_SSL(host, 465, timeout=60) as smtp:
        smtp.login(nadawca, os.environ["SMTP_PASSWORD"].strip())
        smtp.send_message(mail)
    print("Wysłano na Kindle.")


if __name__ == "__main__":
    main()
