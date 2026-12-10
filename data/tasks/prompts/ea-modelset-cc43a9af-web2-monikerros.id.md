Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 21 hubungan.
Judul: Web2 Monikerros

Elemen:
E1. BusinessActor "Loppukäyttäjä"
E2. Product "#3 Järjestelmä"
E3. Container "Monikerrosarkkitehtuuri"
E4. Device "Päätelaite" (di dalam E3)
E5. Node "Sovelluspalvelin" (di dalam E3)
E6. Container "MVC Malli" (di dalam E4)
E7. Path "HTTP(S)" (di dalam E3)
E8. ApplicationInterface "Palvelurajapinta" (di dalam E5)
E9. ApplicationCollaboration "Palvelut" (di dalam E5)
E10. ApplicationInterface "HTML-sivu / Näkymä (View)" (di dalam E6)
E11. ApplicationComponent "Käsittelijä (Controller)" (di dalam E6)
E12. DataObject "JSON Sanoma" (di dalam E7)
E13. DataObject "JSON Malli (Model)" (di dalam E6)
E14. ApplicationCollaboration "Tiedonhallinta" (di dalam E5)
E15. DataObject "Luokkamalli" (di dalam E5)
E16. Node "Tietokantapalvelin" (di dalam E3)
E17. DataObject "Tietokanta, relaatiomalli" (di dalam E16)
E18. BusinessObject "Käsitemalli" (di dalam E3)
E19. Path "TCP/UDP" (di dalam E3)

Hubungan:
R1. Triggering dari E1 ke E10
R2. Association dari E2 ke E7
R3. Association dari E4 ke E7
R4. Access dengan accessType=Write dari E11 ke E13
R5. Access dengan accessType=Write dari E11 ke E12
R6. Realization dari E13 ke E18
R7. Access dengan accessType=Write dari E10 ke E13
R8. Association dari E10 ke E11
R9. Realization dari E12 ke E18
R10. Association dari E5 ke E7
R11. Association dari E5 ke E19
R12. Access dengan accessType=Write dari E8 ke E12
R13. Serving dari E8 ke E9
R14. Access dengan accessType=Write dari E8 ke E15
R15. Serving dari E9 ke E14
R16. Access dengan accessType=Write dari E9 ke E15
R17. Realization dari E15 ke E18
R18. Access dengan accessType=Write dari E14 ke E15
R19. Access dengan accessType=Write dari E14 ke E17
R20. Association dari E19 ke E16
R21. Realization dari E17 ke E18
