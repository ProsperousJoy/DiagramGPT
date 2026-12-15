Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 5 relationships.
Title: Web2 MVC

Elements:
E1. Device "Päätelaite"
E2. Container "MVC Malli" (inside E1)
E3. BusinessActor "Loppukäyttäjä"
E4. ApplicationInterface "HTML-sivu / Näkymä (View)" (inside E2)
E5. ApplicationComponent "Käsittelijä (Controller)" (inside E2)
E6. BusinessObject "Käsitemalli"
E7. DataObject "JSON Malli (Model)" (inside E2)

Relationships:
R1. Triggering from E3 to E4
R2. Access with accessType=Write from E5 to E7
R3. Realization from E7 to E6
R4. Access with accessType=Write from E4 to E7
R5. Association from E4 to E5
