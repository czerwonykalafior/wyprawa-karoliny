# Wyprawa Karoliny do Japonii

Rozdziały są w folderze `ksiazka/rozdzialy/`. Każdy push albo merge do `main` publikuje je na
https://czerwonykalafior.github.io/wyprawa-karoliny/

## Nowy rozdział

1. Dodaj plik do `ksiazka/rozdzialy/`, z numerem na początku nazwy: `01-zywiec.md`, `02-....md`.
   Numer ustala kolejność.
2. Zacznij plik od nagłówka `# Tytuł rozdziału`. Trafi do spisu treści.
3. Obrazki trzymaj w `ksiazka/rozdzialy/obrazki/` i wstawiaj tak: `![opis](obrazki/plik.jpg)`.

Strona tytułowa to `ksiazka/rozdzialy/index.md`.

## Podgląd na komputerze

```
pip install -r requirements.txt
mkdocs serve
```

## Wysyłka na Kindle

Każda zmiana w `ksiazka/rozdzialy/` na `main` składa rozdziały w plik EPUB i wysyła go mailem na Kindle.
Ręcznie: Actions → „Wyślij książkę na Kindle” → Run workflow. Tam też można pobrać sam plik EPUB.

Bez poniższej konfiguracji mail nie idzie, a EPUB trzeba pobrać i wysłać samemu.

Jednorazowa konfiguracja:

1. Settings → Secrets and variables → Actions → New repository secret, trzy razy:
   - `KINDLE_EMAIL`: adres Send-to-Kindle czytnika,
   - `SMTP_USER`: adres Gmail, z którego idzie mail,
   - `SMTP_PASSWORD`: hasło do aplikacji Google (nie zwykłe hasło do konta).
2. Na Amazonie dodaj adres z `SMTP_USER` do listy „Approved Personal Document E-mail List”.

Przy innej poczcie niż Gmail dodaj zmienną (Variables) `SMTP_HOST` z adresem serwera (SSL, port 465).
