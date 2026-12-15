Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 20 relationships.
Title: Information Structure View

Elements:
E1. BusinessObject "Customer"
E2. DataObject "Customer File Data"
E3. BusinessObject "Customer File"
E4. DataObject "Damage Claim Data"
E5. DataObject "Insurance Request Data"
E6. BusinessObject "Insurance Request"
E7. BusinessObject "Insurance Policy"
E8. BusinessObject "Damage Claim"
E9. Representation "Claim Form"
E10. BusinessObject "Travel Insurance Policy"
E11. BusinessObject "Car Insurance Policy"
E12. BusinessObject "Home Insurance Policy"
E13. BusinessObject "Liability Insurance Policy"
E14. BusinessObject "Legal aid Insurance Policy"
E15. DataObject "Insurance Policy Data"

Relationships:
R1. Realization from E15 to E11
R2. Realization from E15 to E14
R3. Realization from E15 to E12
R4. Realization from E15 to E10
R5. Realization from E15 to E13
R6. Realization from E5 to E6
R7. Specialization from E14 to E7
R8. Specialization from E13 to E7
R9. Aggregation from E7 to E8
R10. Aggregation from E7 to E6
R11. Realization from E9 to E8
R12. Aggregation from E1 to E3
R13. Specialization from E10 to E7
R14. Realization from E2 to E3
R15. Composition from E3 to E6
R16. Composition from E3 to E7
R17. Composition from E3 to E8
R18. Specialization from E11 to E7
R19. Specialization from E12 to E7
R20. Realization from E4 to E8
