Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 16 relationships.
Title: Cargo Technology Diagram

Elements:
E1. ApplicationService "Cargo Control System"
E2. ApplicationService "Cargo Forwarding System"
E3. ApplicationService "Cargo Management System"
E4. ApplicationService "Warehouse Management System"
E5. ApplicationFunction "Departure Control System"
E6. ApplicationFunction "Cargo Forwarding System"
E7. ApplicationFunction "Freight Planning System"
E8. ApplicationFunction "Warehouse Management System"
E9. ApplicationFunction "Cargo Tracking Application"
E10. ApplicationComponent "CUPPS Platform"
E11. ApplicationComponent "Common Enterprise Software Platform or Cloud Enterprise Platform"
E12. ApplicationComponent "Tracking Platform"
E13. ApplicationComponent "Communication and Messaging Platform"
E14. ApplicationFunction "TTY"
E15. ApplicationFunction "ACARS"
E16. ApplicationFunction "E-MAIL"

Relationships:
R1. Assignment from E12 to E9
R2. Assignment from E10 to E5
R3. Assignment from E13 to E14
R4. Assignment from E13 to E16
R5. Assignment from E13 to E15
R6. Serving from E11 to E13
R7. Serving from E11 to E12
R8. Serving from E11 to E10
R9. Assignment from E11 to E6
R10. Assignment from E11 to E7
R11. Assignment from E11 to E8
R12. Realization from E9 to E1
R13. Realization from E5 to E1
R14. Realization from E6 to E2
R15. Realization from E7 to E3
R16. Realization from E8 to E4
