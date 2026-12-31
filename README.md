# Wyprawa Karoliny do Japonii

Rozdziały są w folderze `ksiazka/`. Każdy push albo merge do `main` publikuje je na
https://czerwonykalafior.github.io/wyprawa-karoliny/

## Nowy rozdział

1. Dodaj plik do `ksiazka/`, z numerem na początku nazwy: `01-zywiec.md`, `02-....md`.
   Numer ustala kolejność.
2. Zacznij plik od nagłówka `# Tytuł rozdziału`. Trafi do spisu treści.
3. Obrazki trzymaj w `ksiazka/obrazki/` i wstawiaj tak: `![opis](obrazki/plik.jpg)`.

Strona tytułowa to `ksiazka/index.md`.

## Podgląd na komputerze

```
pip install -r requirements.txt
mkdocs serve
```
