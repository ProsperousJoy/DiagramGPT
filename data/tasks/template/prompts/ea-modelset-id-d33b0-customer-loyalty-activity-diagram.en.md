Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 15 relationships.
Title: Customer & Loyalty Activity Diagram

Elements:
E1. Artifact "Direct Communication Statistics"
E2. Artifact "Customer Surveys Results"
E3. Artifact "Social Media Data"
E4. Artifact "Customer Relationships Data"
E5. Artifact "After Sales Guidelines"
E6. BusinessProcess "Marketing & Customer Care"
E7. BusinessProcess "Customer Communications" (inside E6)
E8. BusinessProcess "Feedback & Compliant Management" (inside E6)
E9. BusinessProcess "Customer Profile Management" (inside E6)
E10. BusinessProcess "Loyalty Programs" (inside E6)
E11. BusinessProcess "Direct Marketing" (inside E6)
E12. Artifact "Customer Feedback"
E13. Artifact "Summarized Customer Data"
E14. Artifact "Loyalty Accounts"
E15. Artifact "Marketing Campaigns Data"
E16. Artifact "Direct Marketing Guidelines"

Relationships:
R1. Triggering from E7 to E8
R2. Access with accessType=Read from E7 to E1
R3. Access with accessType=Read from E7 to E3
R4. Access with accessType=Write from E7 to E12
R5. Triggering from E8 to E9
R6. Access with accessType=Read from E8 to E5
R7. Access with accessType=Read from E8 to E2
R8. Access with accessType=Write from E8 to E13
R9. Triggering from E9 to E10
R10. Access with accessType=Read from E9 to E4
R11. Access with accessType=Write from E9 to E14
R12. Access with accessType=Read from E10 to E15
R13. Access with accessType=Write from E10 to E15
R14. Access with accessType=Write from E10 to E16
R15. Triggering from E10 to E11
