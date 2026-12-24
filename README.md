# security-automation-exam
Examinerande kursuppgift

## Säkerhetsregler
1. Ett aktiverat administratörskonto ska ha MFA.
2. Ett aktiverat konto som inte har använts på 90 dagar eller mer är en avvikelse.
3. Avstängda konton undantas från båda reglerna.

## Filer
    main.py            startar programmet
    data_loader.py     läser users.json och hanterar filfel
    checks.py          de två säkerhetsreglerna, utan utskrifter
    report.py          bygger och skriver ut rapporten
    config/security_config.json
    data/users.json     simulerade användare.
    tests/test_security.py  tester
    README.md           Beskrivning av projektet.
    .gitignore          Ignorerade delar för repot.
    utvecklingslogg.md  Logg för arbetets gång per datum.