Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 18 hubungan.
Judul: Value Stream - Business Capabiliyt - Process Cross Mapping Meta-Model

Elemen:
E1. Label (tanpa label)
E2. Label (tanpa label)
E3. Driver "Driver"
E4. ValueStream "Acquire Loan"
E5. BusinessActor "Triggering Stakeholder"
E6. CourseOfAction "Value Proposition"
E7. ValueStream "1. Find Financial Solutions"
E8. ValueStream "2. Receive Calculation(s)"
E9. ValueStream "3. Receive Quote"
E10. ValueStream "4. Receive Credit"
E11. ValueStream "5. Deliver Asset"
E12. Label "Value Stream Stage"
E13. Capability "L3 Offer Negotiation"
E14. Capability "L3 Quote"
E15. Capability "L2 Document Generation"
E16. BusinessProcess "L2 Selling"
E17. BusinessProcess "L1 Marketing & Sales"

Hubungan:
R1. Composition dari E4 ke E11
R2. Composition dari E4 ke E7
R3. Composition dari E4 ke E8
R4. Composition dari E4 ke E10
R5. Composition dari E4 ke E9
R6. Influence dari E4 ke E3
R7. Realization dari E4 ke E6
R8. Serving dari E13 ke E9
R9. Serving dari E14 ke E9
R10. Serving dari E15 ke E9
R11. Composition dari E17 ke E16
R12. Realization dari E16 ke E14
R13. Triggering dari E8 ke E9
R14. Triggering dari E9 ke E10
R15. Triggering dari E10 ke E11
R16. Triggering dari E7 ke E8
R17. Line dari E12 ke E11
R18. Association dengan isDirected=true dari E5 ke E4
