Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 17 relationships.
Title: Flight Ops Capability Diagram

Elements:
E1. Capability "Flight Operations"
E2. Capability "Operational Flight Planning"
E3. Capability "Operations Planning & Control"
E4. Capability "Flight Support"
E5. Capability "Crew Management"
E6. BusinessProcess "Ops Control Period Preparation"
E7. BusinessProcess "Flight Crew Process"
E8. BusinessProcess "Crew Roster Publication"
E9. BusinessProcess "Fleet Assignment"
E10. BusinessProcess "Short-term Maintenance Planning and Tracking"
E11. BusinessProcess "Preparing the day of Operation"
E12. BusinessProcess "Crew Pairing"
E13. BusinessProcess "Aircraft Rotation Refinement"
E14. BusinessProcess "Crew Rostering"
E15. BusinessProcess "Long-term Maintenance Planning"
E16. BusinessProcess "Crew Tracking"
E17. BusinessProcess "Tail Assignment"
E18. BusinessProcess "Disruption Management"

Relationships:
R1. Composition from E1 to E3
R2. Composition from E1 to E2
R3. Composition from E1 to E5
R4. Composition from E1 to E4
R5. Realization from E17 to E2
R6. Realization from E10 to E3
R7. Realization from E11 to E4
R8. Realization from E6 to E3
R9. Realization from E15 to E2
R10. Realization from E7 to E4
R11. Realization from E9 to E2
R12. Realization from E18 to E5
R13. Realization from E16 to E5
R14. Realization from E14 to E5
R15. Realization from E8 to E5
R16. Realization from E12 to E5
R17. Realization from E13 to E2
