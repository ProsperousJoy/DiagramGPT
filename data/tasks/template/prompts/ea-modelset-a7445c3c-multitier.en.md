Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 2 relationships.
Title: multitier

Elements:
E1. ApplicationCollaboration "Asiakas"
E2. Device "Päätelaite" (inside E1)
E3. ApplicationCollaboration "Logiikka"
E4. Node "Sovelluspalvelin" (inside E3)
E5. ApplicationCollaboration "Tieto"
E6. Artifact "Tietovarasto" (inside E5)

Relationships:
R1. Serving from E2 to E4
R2. Access with accessType=Write from E4 to E6
