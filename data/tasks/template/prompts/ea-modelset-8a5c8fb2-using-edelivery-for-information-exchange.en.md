Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 15 relationships.
Title: Using eDelivery for information exchange

Elements:
E1. BusinessRole "User"
E2. BusinessProcess "Execute Public Service"
E3. BusinessProcess "Provide data"
E4. BusinessProcess "Find and retrieve evidence from data provider" (inside E2)
E5. BusinessRole "Data Consumer"
E6. BusinessObject "Evidence Request"
E7. BusinessRole "Data Provider"
E8. BusinessRole "Access Point Provider (DC)"
E9. BusinessService "eDelivery Service"
E10. BusinessObject "AS4 Message"
E11. BusinessService "eDelivery Service"
E12. BusinessRole "Access Point Provider (DP)"

Relationships:
R1. Assignment from E5 to E2
R2. Assignment from E7 to E3
R3. Serving from E2 to E1
R4. Access with accessType=Write from E4 to E6
R5. Flow from E4 to E9
R6. Serving from E9 to E4
R7. Access with accessType=Write from E9 to E10
R8. Flow from E9 to E11
R9. Assignment from E8 to E9
R10. Access with accessType=Read from E11 to E10
R11. Triggering from E11 to E3
R12. Flow from E11 to E3
R13. Assignment from E12 to E11
R14. Access with accessType=Read from E3 to E6
R15. Aggregation from E10 to E6
