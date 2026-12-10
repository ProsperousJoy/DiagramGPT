Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 12 hubungan.
Judul: Relatie services en processen

Elemen:
E1. BusinessRole "Intaker"
E2. BusinessRole "Behandelaar"
E3. BusinessProcess "Uitvoeren intake"
E4. BusinessProcess "Toetsen indieningsvereisten"
E5. BusinessProcess "Behandelen inhoudelijk"
E6. BusinessProcess "Besluiten aanvraag"
E7. BusinessProcess "Leveren besluit"
E8. BusinessRole "Adviseur (ketenpartner)"
E9. BusinessRole "Klant"

Hubungan:
R1. Triggering dari E5 ke E6
R2. Triggering dari E6 ke E7
R3. Flow dari E7 ke E9
R4. Triggering dari E4 ke E5
R5. Triggering dari E3 ke E4
R6. Assignment dari E2 ke E5
R7. Assignment dari E2 ke E7
R8. Assignment dari E2 ke E4
R9. Assignment dari E2 ke E6
R10. Assignment dari E8 ke E5
R11. Assignment dari E1 ke E3
R12. Assignment dari E9 ke E3
