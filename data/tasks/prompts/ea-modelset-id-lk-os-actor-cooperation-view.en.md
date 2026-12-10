Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 19 relationships.
Title: Actor Cooperation view

Elements:
E1. BusinessActor "Archisurance"
E2. BusinessActor "Front Office" (inside E1)
E3. BusinessRole "Customer"
E4. BusinessInterface "phone"
E5. BusinessActor "Customer Relations" (inside E2)
E6. BusinessActor "Intermediary Relations" (inside E2)
E7. BusinessRole "Intermediary"
E8. BusinessInterface "e-mail"
E9. BusinessInterface "GIM"
E10. BusinessActor "Document Processing SSC" (inside E1)
E11. BusinessCollaboration "collaboration"
E12. BusinessRole "Customer's Bank"
E13. BusinessInterface "mail"
E14. BusinessActor "Back Office" (inside E1)
E15. BusinessActor "Home & Away" (inside E14)
E16. BusinessActor "Car" (inside E14)
E17. BusinessActor "Legal Aid" (inside E14)
E18. BusinessActor "HRM" (inside E1)
E19. BusinessActor "Product Development" (inside E1)
E20. BusinessActor "Finance" (inside E1)

Relationships:
R1. Flow from E14 to E20
R2. Flow from E14 to E10
R3. Flow from E14 to E19
R4. Flow from E14 to E18
R5. Association from E5 to E4
R6. Flow from E5 to E10
R7. Flow from E10 to E6
R8. Flow from E12 to E20
R9. Aggregation from E11 to E12
R10. Aggregation from E11 to E10
R11. Serving from E4 to E3
R12. Association from E4 to E6
R13. Serving from E4 to E7
R14. Association from E8 to E5
R15. Serving from E8 to E3
R16. Association from E9 to E6
R17. Serving from E9 to E7
R18. Association from E13 to E10
R19. Serving from E13 to E3
