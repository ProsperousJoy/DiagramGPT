Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 20 relationships.
Title: Network & Alliances Activity Diagram

Elements:
E1. Artifact "Network & Fleet Strategy"
E2. Artifact "Historical Sales Statistics"
E3. Artifact "Market Data Report"
E4. Artifact "Joint Venture & Statistics Report"
E5. Artifact "Flight Plan"
E6. BusinessProcess "Network & Fleet Planning Process"
E7. BusinessProcess "Network & Fleet Planning" (inside E6)
E8. BusinessProcess "Network Management" (inside E6)
E9. BusinessProcess "Network & Fleet Operations" (inside E6)
E10. BusinessProcess "Network Data Analysis" (inside E6)
E11. BusinessProcess "Scheduling Codeshare" (inside E6)
E12. Artifact "Network Requirements"
E13. Artifact "Commercial Partners Doc"
E14. Artifact "O&D Insights Model"
E15. Artifact "Codeshares"
E16. Artifact "Calculated Fleet Sizes"
E17. Artifact "Design Flight Network"
E18. Artifact "Gathered Flight Costs"
E19. Artifact "Alliance & Statistics Report"
E20. Artifact "Optimized Schedule"

Relationships:
R1. Access with accessType=Read from E7 to E1
R2. Access with accessType=Write from E7 to E12
R3. Access with accessType=Write from E7 to E16
R4. Triggering from E7 to E8
R5. Triggering from E8 to E9
R6. Access with accessType=Read from E8 to E2
R7. Access with accessType=Write from E8 to E13
R8. Access with accessType=Write from E8 to E17
R9. Triggering from E9 to E10
R10. Access with accessType=Read from E9 to E3
R11. Access with accessType=Write from E9 to E18
R12. Access with accessType=Read from E9 to E18
R13. Access with accessType=Write from E9 to E14
R14. Triggering from E10 to E11
R15. Access with accessType=Read from E10 to E14
R16. Access with accessType=Write from E10 to E19
R17. Access with accessType=Read from E11 to E5
R18. Access with accessType=Read from E11 to E4
R19. Access with accessType=Write from E11 to E15
R20. Access with accessType=Write from E11 to E20
