Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 7 hubungan.
Judul: KV09 Tonen en bijwerken lopende zaken en mijn gegevens view

Elemen:
E1. ApplicationService "Tonen en bijwerken mijn gegevens (burger)"
E2. ApplicationService "Tonen en bijwerken mijn gegevens (bedrijf)"
E3. ApplicationService "Tonen lopende & afgesloten zaken"
E4. ApplicationService "Tonen berichten"
E5. ApplicationService "Beheren en verwerken van persoonlijke voorkeuren"
E6. ApplicationService "Tonen persoonsgegevens gebruik"
E7. ApplicationService "Tonen en bijwerken lopende zaken en mijn gegevens"
E8. ApplicationComponent "Mijngemeentecomponent"

Hubungan:
R1. Aggregation dari E7 ke E4
R2. Aggregation dari E7 ke E1
R3. Aggregation dari E7 ke E6
R4. Aggregation dari E7 ke E2
R5. Aggregation dari E7 ke E3
R6. Aggregation dari E7 ke E5
R7. Realization dari E8 ke E7
