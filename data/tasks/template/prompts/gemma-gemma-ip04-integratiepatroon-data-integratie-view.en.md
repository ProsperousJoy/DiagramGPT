Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 12 relationships.
Title: IP04 Integratiepatroon data integratie view

Elements:
E1. ApplicationComponent "Informatiesysteem A"
E2. ApplicationComponent "Informatiesysteem B"
E3. ApplicationService "Creëer gegeven"
E4. ApplicationService "Verwijder gegeven"
E5. ApplicationService "Muteer gegeven"
E6. ApplicationService "Lees gegeven"
E7. ApplicationComponent "Database Management Systeem (DBMS)"

Relationships:
R1. Serving from E3 to E2
R2. Serving from E3 to E1
R3. Serving from E4 to E2
R4. Serving from E4 to E1
R5. Serving from E5 to E2
R6. Serving from E5 to E1
R7. Serving from E6 to E2
R8. Serving from E6 to E1
R9. Realization from E7 to E3
R10. Realization from E7 to E4
R11. Realization from E7 to E5
R12. Realization from E7 to E6
