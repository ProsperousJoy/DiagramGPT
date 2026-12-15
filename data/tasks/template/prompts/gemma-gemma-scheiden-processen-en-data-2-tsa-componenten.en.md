Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 4 elements and 2 relationships.
Title: Scheiden processen en data 2 TSA-componenten

Elements:
E1. ApplicationComponent "Taak-specifiek component 1"
E2. DataObject "Herbruikbare Data" (inside E1)
E3. ApplicationInterface "API" (inside E1)
E4. ApplicationComponent "Taak-specifiek component 2"

Relationships:
R1. Flow from E3 to E4
R2. Access with accessType=Read from E3 to E2
