## 23/12-1
Vad: 
    Satte upp grundstrukturen och satte ett upplägg för arbetet.
    Skapade och klona github repo. 
    Dokumenterade säkerhetsregler. Fokus är att förstärka användandet av MFA och upptäcka flertalet misslyckade inloggningar.
    Kodregler: hålla koden kort och konsis på nybörjarnivå, bara grundfunktioner.
    I repot finns dessa filer nu. Jag har för tillfället tagit bort allt med API tills frågan är besvarad. 
    main.py            startar programmet
    config_loader.py   läser och validerar inställningar (läggs till i pass 4)
    data_loader.py     läser users.json och hanterar filfel
    checks.py          de två säkerhetsreglerna, utan utskrifter
    report.py          bygger och skriver ut rapporten
    config/security_config.json   (läggs till i pass 4)
    data/users.json     simulerade användare.
    tests/test_security.py  tester
    README.md           Beskrivning av projektet.
    requirements.txt    Krav
    .gitignore          Ignorerade delar för repot.
    utvecklingslogg.md  Logg för arbetets gång per datum.
Fråga till AI: Diskuterade upplägg och planerade ut arbetspass för uppgiften. Prata om omfång och vilket alternativ som jag ville välja. 
Förslag: En blanding av A och B.
Mitt beslut och varför: Bara A, då uppgiften ville att man skulle välja en tydlig väg.
Hur jag kontrollerade det (test, förväntat, faktiskt):
Commit: Grundfiler enligt fas 1 av planen.
-------
Vad: 
Fråga till AI: 
Förslag:
Mitt Beslut och varför:
Commit: