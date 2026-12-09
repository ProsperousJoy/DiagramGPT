Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 7 hubungan.
Judul: LV03 Inloggen overheid (DigiD en eHerkenning) view

Elemen:
E1. BusinessService "Inloggen op websites van overheid en zorg"
E2. ApplicationComponent "E-herkenning voor bedrijven"
E3. ApplicationComponent "DigiD"
E4. ApplicationService "eHerkenning authenticatie en machtigingenservice"
E5. ApplicationService "DigiD authenticatieservice (basis en middel)"
E6. Constraint "Afsprakenstelsel eHerkenning - Koppelvlak DV-HM"
E7. Constraint "DigiD SAML koppelvlak"
E8. Constraint "DigiD CGI koppelvlak"

Hubungan:
R1. Realization dari E5 ke E7
R2. Realization dari E5 ke E8
R3. Realization dari E3 ke E5
R4. Realization dari E3 ke E1
R5. Realization dari E4 ke E6
R6. Realization dari E2 ke E4
R7. Realization dari E2 ke E1
