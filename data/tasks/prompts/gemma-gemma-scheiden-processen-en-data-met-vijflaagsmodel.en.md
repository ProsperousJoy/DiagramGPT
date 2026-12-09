Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 1 relationships.
Title: Scheiden processen en data met vijflaagsmodel

Elements:
E1. BusinessRole "Dienstenafnemer"
E2. ApplicationComponent "Taak-specifiek component 1" (inside E1)
E3. BusinessRole "Intermediair"
E4. BusinessRole "Dienstenaanbieder"
E5. ApplicationComponent "Register component" (inside E4)
E6. ApplicationInterface "API" (inside E5)
E7. DataObject "Herbruikbare Data" (inside E5)

Relationships:
R1. Access with accessType=Read from E6 to E7
