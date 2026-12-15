Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 10 relationships.
Title: Business Function View

Elements:
E1. BusinessRole "Intermediary"
E2. BusinessRole "Customer"
E3. BusinessRole "Insurer"
E4. BusinessFunction "Maintaining Intermediary Relations" (inside E3)
E5. BusinessFunction "Maintaining Customer Relations" (inside E3)
E6. BusinessFunction "Contracting" (inside E3)
E7. BusinessFunction "Claims Handling" (inside E3)
E8. BusinessRole "Customer's Bank"
E9. BusinessFunction "Asset Management" (inside E3)
E10. BusinessFunction "Financial Handling" (inside E3)

Relationships:
R1. Flow from E9 to E10
R2. Flow from E9 to E6
R3. Flow from E7 to E2
R4. Flow from E7 to E5
R5. Flow from E7 to E10
R6. Flow from E6 to E4
R7. Flow from E1 to E4
R8. Flow from E2 to E1
R9. Flow from E2 to E5
R10. Flow from E8 to E10
