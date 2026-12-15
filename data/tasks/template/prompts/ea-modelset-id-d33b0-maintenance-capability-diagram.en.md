Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 13 relationships.
Title: Maintenance Capability Diagram

Elements:
E1. Capability "Maintenance"
E2. Capability "Maintenance & Testing"
E3. BusinessProcess "Maintenance Process"
E4. BusinessProcess "Maintenance Planning" (inside E3)
E5. BusinessProcess "Gather Data and Calculate Downtime" (inside E3)
E6. BusinessProcess "Preventive Maintenance" (inside E3)
E7. BusinessProcess "Compulsory Maintenance" (inside E3)
E8. BusinessProcess "Operational Maintenance" (inside E3)
E9. BusinessProcess "Product Testing" (inside E3)

Relationships:
R1. Realization from E3 to E1
R2. Triggering from E4 to E5
R3. Realization from E4 to E2
R4. Triggering from E5 to E6
R5. Realization from E5 to E2
R6. Triggering from E6 to E7
R7. Realization from E6 to E2
R8. Triggering from E7 to E8
R9. Realization from E7 to E2
R10. Triggering from E8 to E9
R11. Realization from E8 to E2
R12. Realization from E9 to E2
R13. Composition from E1 to E2
