Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 27 relationships.
Title: Flight Ops Technology Diagram

Elements:
E1. ApplicationService "Flight Deck Support System"
E2. ApplicationService "Cabin Crew Support System"
E3. ApplicationService "Onboard Communication System"
E4. ApplicationService "Operations Control System"
E5. ApplicationService "Slot Manager"
E6. ApplicationFunction "Electronic Flight Bag"
E7. ApplicationFunction "ACARS"
E8. ApplicationFunction "Purser Mobile Device"
E9. ApplicationFunction "Onboard Interphone"
E10. ApplicationFunction "Operations Control System"
E11. ApplicationFunction "Slot Monitor"
E12. ApplicationComponent "Flight Support"
E13. ApplicationComponent "Operation Control"
E14. ApplicationFunction "Data Exchange System (DAS)"
E15. ApplicationService "Crew Management System"
E16. ApplicationService "Flight Planning Tool"
E17. ApplicationFunction "Pairing Maintenance System"
E18. ApplicationFunction "Crew Assignment & Roster Optimization System"
E19. ApplicationFunction "Fleet Assignment & Optimization System"
E20. ApplicationFunction "Data Exchange System (DAS)"
E21. ApplicationFunction "Pairing Construction & Optimization System"
E22. ApplicationFunction "Flight Plan Calculation System"
E23. ApplicationComponent "Operational Flight Planning"
E24. ApplicationFunction "Crew Assignment System (CAS)"
E25. ApplicationComponent "Crew Management"

Relationships:
R1. Assignment from E23 to E19
R2. Assignment from E23 to E22
R3. Assignment from E23 to E20
R4. Assignment from E13 to E14
R5. Assignment from E13 to E24
R6. Assignment from E13 to E17
R7. Assignment from E13 to E11
R8. Assignment from E13 to E10
R9. Assignment from E25 to E21
R10. Assignment from E25 to E18
R11. Assignment from E12 to E7
R12. Assignment from E12 to E9
R13. Assignment from E12 to E8
R14. Assignment from E12 to E6
R15. Realization from E19 to E16
R16. Realization from E22 to E16
R17. Realization from E21 to E15
R18. Realization from E18 to E15
R19. Realization from E10 to E4
R20. Realization from E11 to E5
R21. Serving from E17 to E21
R22. Serving from E24 to E18
R23. Association from E14 to E20
R24. Realization from E6 to E1
R25. Realization from E8 to E2
R26. Realization from E9 to E3
R27. Realization from E7 to E1
