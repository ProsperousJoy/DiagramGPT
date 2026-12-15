Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 27 hubungan.
Judul: 07. Object model summary

Elemen:
E1. Label "Object Model Summary"
E2. Label "Based on ISA-95 Part I Figure 24, page 77 All associations can be interpreted as right-to-left "Corresponds to a..." relation"
E3. BusinessObject "Production schedule"
E4. BusinessObject "Production performance"
E5. BusinessObject "Production rule"
E6. BusinessObject "Production request"
E7. BusinessObject "Production response"
E8. BusinessObject "Production capability"
E9. BusinessObject "Process segment capability"
E10. BusinessObject "Product segment"
E11. BusinessObject "Segment requirement"
E12. BusinessObject "Segment response"
E13. DataObject "Resource segment capability"
E14. DataObject "Resource capability"
E15. DataObject "Resource specification"
E16. DataObject "Resource requirement"
E17. DataObject "Resource actual"
E18. DataObject "Resource capability property"
E19. DataObject "Resource segment capability property"
E20. DataObject "Resource specification property"
E21. DataObject "Resource requirement property"
E22. DataObject "Resource actual property"

Hubungan:
R1. Aggregation dari E3 ke E6
R2. Aggregation dari E4 ke E7
R3. Aggregation dari E5 ke E10
R4. Aggregation dari E6 ke E11
R5. Aggregation dari E7 ke E12
R6. Association dari E7 ke E6
R7. Association dari E10 ke E9
R8. Association dari E11 ke E10
R9. Association dari E12 ke E11
R10. Aggregation dari E14 ke E18
R11. Realization dari E14 ke E8
R12. Aggregation dari E13 ke E19
R13. Realization dari E13 ke E9
R14. Association dari E13 ke E14
R15. Aggregation dari E15 ke E20
R16. Realization dari E15 ke E10
R17. Association dari E15 ke E13
R18. Aggregation dari E16 ke E21
R19. Realization dari E16 ke E11
R20. Association dari E16 ke E15
R21. Aggregation dari E17 ke E22
R22. Realization dari E17 ke E12
R23. Association dari E17 ke E16
R24. Association dari E19 ke E18
R25. Association dari E20 ke E19
R26. Association dari E21 ke E20
R27. Association dari E22 ke E21
