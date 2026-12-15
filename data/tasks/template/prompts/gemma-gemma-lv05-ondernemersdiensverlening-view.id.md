Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 10 hubungan.
Judul: LV05 Ondernemersdiensverlening view

Elemen:
E1. BusinessService "Informatieverstrekking regels bedrijven"
E2. BusinessService "Digitaal berichten uitwisselen met Nederlandse overheidsorganisaties"
E3. BusinessService "Openbare overheidsinformatie voor ondernemers"
E4. BusinessService "Samenwerking tussen overheid en ondernemers"
E5. BusinessService "Aanvragen vergunningen voor ondernemers"
E6. ApplicationComponent "Antwoord voor Bedrijven (en berichtenbox)"
E7. ApplicationComponent "Ondernemersplein.nl"
E8. ApplicationComponent "Ondernemingsdossier"
E9. ApplicationService "Aanleveren gemeentelijke informatie"
E10. ApplicationService "Berichtuitwisseling berichtenbox bedrijven"
E11. Constraint "Koppelvlak berichtenbox voor ondernemers"

Hubungan:
R1. Realization dari E6 ke E1
R2. Realization dari E6 ke E9
R3. Realization dari E6 ke E2
R4. Realization dari E6 ke E10
R5. Realization dari E7 ke E3
R6. Realization dari E8 ke E4
R7. Realization dari E8 ke E5
R8. Serving dari E10 ke E7
R9. Serving dari E10 ke E8
R10. Realization dari E10 ke E11
