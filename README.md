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
| `audit.log` | Loggfil, skapas när programmet körs |

## Köra programmet

Kräver Python 3. Inga extra paket behövs. Stå i projektmappen.

```
py main.py
py test_security.py
```

På macOS och Linux skriver du `python3` i stället för `py`.

När alla tester är godkända visas `All tests passed` sist i utskriften.

## Felhantering

- Filen saknas: `ERROR: data/users.json not found.`
- Filen är tom eller trasig: `ERROR: data/users.json is not valid JSON.`
- Listan är tom: `ERROR: No data found in JSON file.`
- Ett konto har ogiltiga värden: till exempel `ERROR: Invalid role: {...}.`

Alla meddelanden slutar med `No checks were run.`

## Loggfil

Varje körning lägger till rader i `audit.log`, en händelse per rad i
JSON-format, så att till exempel ett SIEM kan läsa filen.

| Händelse | Betyder |
|---|---|
| `mfa_missing` | Kontot saknar MFA |
| `account_inactive` | Kontot har inte använts på 90 dagar eller mer |
| `audit_completed` | Granskningen är klar |
| `audit_failed` | Granskningen kunde inte köras |

## Begränsningar

- Programmet stannar vid det första felaktiga kontot.
- Det ser inte om ett konto är avstängt.
- Samma gräns på 90 dagar gäller för alla roller.
- Loggfilen växer och bör roteras i drift.

## AI-användning

AI har använts assisterande för följande delar:
- Dela upp arbetet i faser där varje fas innehåller tydliga moment som jag själv bockat av.
- Muntligen byggt upp kodförslagen som provades och godkändes av mig.
- Assisterande vid framtagning av tester.
- Summerande av struktur för README filen.

Det är jag som användare som slutligen granskat koden och förslagen innan de införs och commitas/pushas i git/GitHub.