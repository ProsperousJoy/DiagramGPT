Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 20 relationships.
Title: Ground Ops Technology Diagram

Elements:
E1. ApplicationService "Load Planning Tool"
E2. ApplicationService "Resource Planning Tool"
E3. ApplicationService "Airport Management System"
E4. ApplicationService "Passenger and Departure Control System"
E5. ApplicationFunction "Resource Planning Tool"
E6. ApplicationFunction "Airport Management System"
E7. ApplicationFunction "Airline Management System"
E8. ApplicationFunction "Passenger and Baggage Processing Application/Departure Control System"
E9. ApplicationFunction "Load Planning Tool"
E10. ApplicationComponent "Common Enterprise Software Platform or Cloud Enterprise Platform"
E11. ApplicationComponent "Tracking Platform"
E12. ApplicationComponent "CUPPS Platform"
E13. ApplicationComponent "Communication and Messaging Platform"
E14. ApplicationFunction "Baggage Tracking Application"
E15. ApplicationFunction "TTY"
E16. ApplicationFunction "ACARS"
E17. ApplicationFunction "E-MAIL"
E18. ApplicationFunction "(other) ..."
E19. ApplicationService "Baggage Tracking System"

Relationships:
R1. Assignment from E10 to E7
R2. Assignment from E10 to E6
R3. Assignment from E10 to E9
R4. Assignment from E10 to E5
R5. Serving from E10 to E13
R6. Serving from E10 to E11
R7. Serving from E10 to E12
R8. Realization from E5 to E2
R9. Realization from E9 to E1
R10. Realization from E6 to E3
R11. Realization from E7 to E4
R12. Serving from E19 to E8
R13. Assignment from E13 to E15
R14. Assignment from E13 to E16
R15. Assignment from E13 to E17
R16. Assignment from E13 to E18
R17. Assignment from E11 to E14
R18. Realization from E14 to E19
R19. Assignment from E12 to E8
R20. Realization from E8 to E4
