Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 20 hubungan.
Judul: Information Structure View

Elemen:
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

Hubungan:
R1. Specialization dari E13 ke E7
R2. Specialization dari E14 ke E7
R3. Specialization dari E10 ke E7
R4. Specialization dari E12 ke E7
R5. Realization dari E4 ke E8
R6. Specialization dari E11 ke E7
R7. Composition dari E3 ke E6
R8. Composition dari E3 ke E7
R9. Composition dari E3 ke E8
R10. Realization dari E2 ke E3
R11. Aggregation dari E1 ke E3
R12. Realization dari E9 ke E8
R13. Aggregation dari E7 ke E8
R14. Aggregation dari E7 ke E6
R15. Realization dari E5 ke E6
R16. Realization dari E15 ke E12
R17. Realization dari E15 ke E14
R18. Realization dari E15 ke E13
R19. Realization dari E15 ke E10
R20. Realization dari E15 ke E11
