Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 14 relationships.
Title: Ecosystem Map

Elements:
E1. Meaning "Product Information"
E2. Value "Insurance Premiums"
E3. BusinessActor "ArchiSurance"
E4. BusinessActor "Insurance Intermediary"
E5. Value "Commission"
E6. Meaning "Insurance Policy"
E7. Meaning "Product Offering"
E8. Value "Insurance Premium"
E9. Product "Insurance"
E10. BusinessActor "Customer"

Relationships:
R1. Flow from E3 to E4
R2. Association from R1 to E1
R3. Flow from E3 to E10
R4. Association from R3 to E9
R5. Flow from E3 to E4
R6. Association from R5 to E5
R7. Flow from E3 to E10
R8. Association from R7 to E6
R9. Flow from E4 to E10
R10. Association from R9 to E7
R11. Flow from E4 to E3
R12. Association from R11 to E2
R13. Flow from E10 to E4
R14. Association from R13 to E8
