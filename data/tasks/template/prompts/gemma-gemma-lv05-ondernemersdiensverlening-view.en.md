Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 10 relationships.
Title: LV05 Ondernemersdiensverlening view

Elements:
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

Relationships:
R1. Realization from E6 to E1
R2. Realization from E6 to E9
R3. Realization from E6 to E2
R4. Realization from E6 to E10
R5. Realization from E7 to E3
R6. Realization from E8 to E4
R7. Realization from E8 to E5
R8. Serving from E10 to E7
R9. Serving from E10 to E8
R10. Realization from E10 to E11
