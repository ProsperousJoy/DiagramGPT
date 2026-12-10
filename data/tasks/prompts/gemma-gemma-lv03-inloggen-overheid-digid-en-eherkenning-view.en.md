Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 7 relationships.
Title: LV03 Inloggen overheid (DigiD en eHerkenning) view

Elements:
E1. BusinessService "Inloggen op websites van overheid en zorg"
E2. ApplicationComponent "E-herkenning voor bedrijven"
E3. ApplicationComponent "DigiD"
E4. ApplicationService "eHerkenning authenticatie en machtigingenservice"
E5. ApplicationService "DigiD authenticatieservice (basis en middel)"
E6. Constraint "Afsprakenstelsel eHerkenning - Koppelvlak DV-HM"
E7. Constraint "DigiD SAML koppelvlak"
E8. Constraint "DigiD CGI koppelvlak"

Relationships:
R1. Realization from E5 to E7
R2. Realization from E5 to E8
R3. Realization from E3 to E5
R4. Realization from E3 to E1
R5. Realization from E4 to E6
R6. Realization from E2 to E4
R7. Realization from E2 to E1
