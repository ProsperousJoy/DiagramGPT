Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 9 hubungan.
Judul: Relatie bedrijfsobjecten en processen

Elemen:
E1. BusinessObject "zaak"
E2. BusinessProcess "Uitvoeren intake"
E3. BusinessProcess "Toetsen indieningsvereisten"
E4. BusinessProcess "Behandelen inhoudelijk"
E5. BusinessProcess "Besluiten aanvraag"
E6. BusinessProcess "Leveren besluit"

Hubungan:
R1. Triggering dari E4 ke E5
R2. Access dengan accessType=Write dari E4 ke E1 "bijwerken"
R3. Triggering dari E5 ke E6
R4. Access dengan accessType=Write dari E5 ke E1 "bijwerken"
R5. Access dengan accessType=Write dari E6 ke E1 "bijwerken"
R6. Triggering dari E3 ke E4
R7. Access dengan accessType=Write dari E3 ke E1 "bijwerken"
R8. Triggering dari E2 ke E3
R9. Access dengan accessType=Write dari E2 ke E1 "registreren"
