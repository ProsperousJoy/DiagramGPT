Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 10 relationships.
Title: Organization Overview

Elements:
E1. BusinessActor "Wild River Control Department"
E2. BusinessRole "Monitoring"
E3. BusinessService "Hazard Monitoring"
E4. BusinessRole "Population"
E5. Location "Headquarter"
E6. Location "Main Office" (inside E5)
E7. BusinessRole "Management"
E8. BusinessService "Protective Structures Management"
E9. Location "Secondary Offices" (inside E5)
E10. BusinessRole "Recovery"
E11. BusinessService "Damage Management"

Relationships:
R1. Serving from E3 to E4
R2. Serving from E8 to E4
R3. Serving from E11 to E4
R4. Assignment from E2 to E3
R5. Assignment from E7 to E8
R6. Assignment from E10 to E11
R7. Association from E1 to E2
R8. Association from E1 to E7
R9. Association from E1 to E10
R10. Association from E1 to E5
