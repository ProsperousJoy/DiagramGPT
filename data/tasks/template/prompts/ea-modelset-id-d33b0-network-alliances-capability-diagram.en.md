Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 15 relationships.
Title: Network & Alliances Capability Diagram

Elements:
E1. Capability "Network & Alliances"
E2. Capability "Co-operations & Alliances"
E3. Capability "Network Data Analysis"
E4. Capability "Fleet Planning"
E5. Capability "Network Management"
E6. Capability "Scheduling Codeshare"
E7. BusinessProcess "Network & Fleet Planning Process"
E8. BusinessProcess "Network & Fleet Planning" (inside E7)
E9. BusinessProcess "Network Management" (inside E7)
E10. BusinessProcess "Network & Fleet Operations" (inside E7)
E11. BusinessProcess "Network Data Analysis" (inside E7)
E12. BusinessProcess "Scheduling Codeshare" (inside E7)

Relationships:
R1. Realization from E7 to E1
R2. Triggering from E8 to E9
R3. Realization from E8 to E4
R4. Triggering from E9 to E10
R5. Realization from E9 to E5
R6. Triggering from E10 to E11
R7. Realization from E10 to E2
R8. Triggering from E11 to E12
R9. Realization from E11 to E3
R10. Realization from E12 to E6
R11. Composition from E1 to E6
R12. Composition from E1 to E3
R13. Composition from E1 to E2
R14. Composition from E1 to E4
R15. Composition from E1 to E5
