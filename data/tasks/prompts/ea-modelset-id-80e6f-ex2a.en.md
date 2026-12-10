Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 9 relationships.
Title: ex2a

Elements:
E1. BusinessActor "Shared Service Center"
E2. BusinessActor "Back Office"
E3. BusinessActor "Front Office"
E4. BusinessFunction "Customer Relations" (inside E3)
E5. BusinessFunction "Claims" (inside E2)
E6. BusinessFunction "Document Processing" (inside E1)
E7. BusinessFunction "Marketing" (inside E3)
E8. BusinessFunction "Actuarial" (inside E2)
E9. BusinessFunction "Finance" (inside E2)
E10. BusinessFunction "Underwriting" (inside E2)
E11. BusinessRole "Bank"

Relationships:
R1. Flow from E2 to E6 "5"
R2. Flow from E8 to E10 "1a"
R3. Flow from E8 to E9 "1b"
R4. Flow from E8 to E7 "3"
R5. Flow from E5 to E8 "2"
R6. Flow from E5 to E9 "4"
R7. Flow from E9 to E11 "6"
R8. Flow from E6 to E2 "5"
R9. Flow from E11 to E9 "6"
