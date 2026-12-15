Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: Scheiden processen en data met register-component

Elements:
E1. ApplicationComponent "Register component"
E2. ApplicationComponent "Taak-specifiek component 1"
E3. ApplicationInterface "API" (inside E1)
E4. ApplicationComponent "Taak-specifiek component 2"
E5. DataObject "Herbruikbare Data" (inside E1)

Relationships:
R1. Flow from E2 to E3
R2. Access with accessType=Read from E3 to E5
R3. Flow from E3 to E2
R4. Flow from E3 to E4
