# User Account Audit

Examinerande uppgift 2, Programmering och Automation för Säkerhet.

## Syfte

Programmet granskar användarkonton åt det påhittade företaget Nordic
Enterprise Solutions AB. Det hittar konton som saknar MFA och konton som
inte har använts på länge, så att kontrollen inte behöver göras för hand.

Alla användare är simulerade.

## Säkerhetsregler

1. Alla konton ska ha MFA.
2. Ett konto som inte har använts på 90 dagar eller mer ska granskas.

Fynd på en admin visas som `CRITICAL` och på en vanlig användare som `WARNING`.

## Filer

| Fil | Innehåll |
|---|---|
| `main.py` | Programmet |
| `data/users.json` | Simulerade användare |
| `test_security.py` | Automatiska tester |
| `utvecklingslogg.md` | Anteckningar om arbetet |

## Köra programmet

Kräver Python 3. Inga extra paket behövs. Stå i projektmappen.

```
py main.py
py test_security.py
```

På macOS och Linux skriver du `python3` i stället för `py`.

När alla tester är godkända visas `All tests passed` sist i utskriften.

## Felhantering

- Saknas `users.json` visas ett felmeddelande "ERROR: data/users.json is not valid JSON. No checks were run.".
- Tom eller trasig fil lista i `users.json` visar ett felmeddelande "ERROR: No data found in JSON file. No checks were run.".
- Fel i ett konto visar ett felmeddelande "ERROR: Invalid role: {...}. No checks were run.".
- Är roll, MFA eller antal dagar ogiltigt stoppas programmet med ett
  `AssertionError` som visar vilken användare det gäller.

## Begränsningar

- Programmet stannar vid det första felaktiga kontot.
- Det ser inte om ett konto är avstängt.
- Samma gräns på 90 dagar gäller för alla roller.

## AI-användning

AI har använts assisterande för följande delar:
- Dela upp arbetet i faser där varje fas innehåller tydliga moment som jag själv bockat av.
- Muntligen byggt upp kod assisterande.
- Assisterande vid framtagning av tester.
- Summerande av struktur för README filen.

Det är jag som användare som slutligen granskat koden och förslagen innan de införs och commitas/pushas i git/GitHub.