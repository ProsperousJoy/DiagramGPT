Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 20 relationships.
Title: Product Activity Diagram

Elements:
E1. Artifact "Product Strategy Documentation"
E2. Artifact "Corporate Design"
E3. Artifact "Product Data and Requirements"
E4. Artifact "Customer Experience Report"
E5. Artifact "Market Information"
E6. BusinessProcess "Product Process"
E7. BusinessProcess "Define Strategy, Objectives & Methods" (inside E6)
E8. BusinessProcess "Product & Service Design" (inside E6)
E9. BusinessProcess "Product Development" (inside E6)
E10. BusinessProcess "Overview Product Quality" (inside E6)
E11. BusinessProcess "Manage Customer Experience" (inside E6)
E12. Artifact "Product & Service Description"
E13. Artifact "Customer Experience Design"
E14. Artifact "Customer Experience Guidelines"
E15. Artifact "Offering"
E16. Artifact "Product Experience Design"
E17. Artifact "Product Management"
E18. Artifact "Systems Data"
E19. Artifact "Ancillary Services Report"

Relationships:
R1. Access with accessType=Read from E7 to E1
R2. Access with accessType=Read from E7 to E3
R3. Access with accessType=Read from E7 to E5
R4. Access with accessType=Write from E7 to E13
R5. Access with accessType=Write from E7 to E16
R6. Triggering from E7 to E8
R7. Triggering from E8 to E9
R8. Access with accessType=Write from E8 to E15
R9. Access with accessType=Read from E8 to E2
R10. Triggering from E9 to E11
R11. Access with accessType=Read from E9 to E15
R12. Access with accessType=Write from E9 to E17
R13. Access with accessType=Write from E9 to E12
R14. Triggering from E11 to E10
R15. Access with accessType=Read from E11 to E12
R16. Access with accessType=Write from E11 to E14
R17. Access with accessType=Read from E10 to E14
R18. Access with accessType=Read from E10 to E4
R19. Access with accessType=Write from E10 to E18
R20. Access with accessType=Write from E10 to E19
