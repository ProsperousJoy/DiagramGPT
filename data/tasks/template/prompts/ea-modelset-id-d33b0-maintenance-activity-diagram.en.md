Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 19 relationships.
Title: Maintenance Activity Diagram

Elements:
E1. Artifact "Maintenance Strategy & Planning Documentation"
E2. Artifact "Downtime Reports"
E3. Artifact "Preventive Maintenance Reports"
E4. Artifact "Regulator Requirements"
E5. Artifact "Product Testing Schedule & Report"
E6. BusinessProcess "Maintenance Process"
E7. BusinessProcess "Maintenance Planning" (inside E6)
E8. BusinessProcess "Gather Data and Calculate Downtime" (inside E6)
E9. BusinessProcess "Preventive Maintenance" (inside E6)
E10. BusinessProcess "Compulsory Maintenance" (inside E6)
E11. BusinessProcess "Operational Maintenance" (inside E6)
E12. BusinessProcess "Product Testing" (inside E6)
E13. Artifact "Logistics Requirements"
E14. Artifact "Preventive Maintenance Schedule"
E15. Artifact "Parts Procurement Lists"
E16. Artifact "Monthly Product Assurance Report"
E17. Artifact "Documentation"
E18. Artifact "Compulsory Maintenance Schedules"
E19. Artifact "Operational Maintenance Reports"

Relationships:
R1. Triggering from E7 to E8
R2. Access with accessType=Read from E7 to E1
R3. Access with accessType=Write from E7 to E13
R4. Triggering from E8 to E9
R5. Access with accessType=Read from E8 to E2
R6. Access with accessType=Write from E8 to E14
R7. Triggering from E9 to E10
R8. Access with accessType=Read from E9 to E3
R9. Access with accessType=Write from E9 to E15
R10. Access with accessType=Write from E9 to E18
R11. Triggering from E10 to E11
R12. Access with accessType=Read from E10 to E15
R13. Access with accessType=Write from E10 to E19
R14. Triggering from E11 to E12
R15. Access with accessType=Read from E11 to E4
R16. Access with accessType=Write from E11 to E16
R17. Access with accessType=Read from E11 to E16
R18. Access with accessType=Read from E12 to E5
R19. Access with accessType=Write from E12 to E17
