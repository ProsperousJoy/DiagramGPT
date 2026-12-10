Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 26 relationships.
Title: Actor Cooperation view

Elements:
E1. BusinessActor "Archisurance"
E2. BusinessActor "Front Office" (inside E1)
E3. BusinessRole "Customer"
E4. BusinessInterface "phone"
E5. BusinessActor "Customer Relations" (inside E2)
E6. BusinessActor "Intermediary Relations" (inside E2)
E7. BusinessInterface "phone"
E8. BusinessRole "Intermediary"
E9. BusinessInterface "e-mail"
E10. BusinessInterface "GIM"
E11. BusinessActor "Document Processing SSC" (inside E1)
E12. BusinessCollaboration "collaboration"
E13. BusinessRole "Customer's Bank"
E14. BusinessInterface "mail"
E15. BusinessActor "Back Office" (inside E1)
E16. BusinessActor "Home & Away" (inside E15)
E17. BusinessActor "Car" (inside E15)
E18. BusinessActor "Legal Aid" (inside E15)
E19. BusinessActor "HRM" (inside E1)
E20. BusinessActor "Product Development" (inside E1)
E21. BusinessActor "Finance" (inside E1)

Relationships:
R1. Aggregation from E12 to E11
R2. Aggregation from E12 to E13
R3. Flow from E13 to E21 "confirmation"
R4. Serving from E14 to E3 "write"
R5. Association from E14 to E11
R6. Serving from E7 to E8
R7. Association from E7 to E6
R8. Serving from E10 to E8
R9. Association from E10 to E6
R10. Flow from E19 to E15
R11. Flow from E20 to E15
R12. Flow from E21 to E15 "confirm"
R13. Flow from E21 to E13 "payment"
R14. Flow from E11 to E5 "Claim form (electronic)"
R15. Flow from E11 to E15 "electronic contracts"
R16. Flow from E11 to E6 "Electronic Contracts"
R17. Flow from E5 to E11 "claim form (paper)"
R18. Association from E5 to E4
R19. Flow from E6 to E11 "Intermediary Contracts"
R20. Flow from E15 to E20
R21. Flow from E15 to E21 "payment order"
R22. Flow from E15 to E19
R23. Flow from E15 to E11 "paper contracts"
R24. Serving from E9 to E3 "write"
R25. Association from E9 to E5
R26. Serving from E4 to E3 "call"
