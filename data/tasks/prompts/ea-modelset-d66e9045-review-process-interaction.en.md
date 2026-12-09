Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 7 relationships.
Title: review-process-interaction

Elements:
E1. BusinessInteraction "Review and Process Evidence"
E2. BusinessProcess "Request User Review" (inside E1)
E3. BusinessProcess "Review Evidence" (inside E1)
E4. BusinessProcess "Process Evidence" (inside E1)
E5. BusinessFunction "User Review Management"
E6. BusinessRole "User"
E7. BusinessFunction "Procedure Delivery"
E8. BusinessRole "Data Consumer"

Relationships:
R1. Flow from E2 to E3
R2. Flow from E3 to E4
R3. Serving from E5 to E2
R4. Serving from E7 to E4
R5. Assignment from E8 to E5
R6. Assignment from E8 to E7
R7. Assignment from E6 to E3
