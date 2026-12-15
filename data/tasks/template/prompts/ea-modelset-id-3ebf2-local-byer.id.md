Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 18 hubungan.
Judul: Local Byer

Elemen:
E1. Grouping "Use Case"
E2. Stakeholder "Local Customer" (di dalam E1)
E3. Product "Purchasing Product" (di dalam E1)
E4. ApplicationProcess "Price evaluation" (di dalam E1)
E5. BusinessActor "Local Byer" (di dalam E1)
E6. Representation "Original product label at local language" (di dalam E1)
E7. ApplicationFunction "Capture Image" (di dalam E4)
E8. ApplicationInterface "ISeePricey.APP" (di dalam E1)
E9. ApplicationFunction "Recognize Image" (di dalam E4)
E10. ApplicationService "Price evaluation" (di dalam E1)
E11. Representation "Product digital twin" (di dalam E1)
E12. ApplicationFunction "Formalize Content" (di dalam E4)
E13. ApplicationInterface "ISeePricey GATE App" (di dalam E1)
E14. Value "Price mark" (di dalam E1)
E15. ApplicationFunction "Analyze Content" (di dalam E4)
E16. ApplicationInterface "ISeePricey Camunda Core" (di dalam E1)
E17. Representation "Price markup" (di dalam E1)
E18. ApplicationFunction "Mark product label" (di dalam E4)

Hubungan:
R1. Association dari E2 ke E3 "Wants to purchase"
R2. Association dari E6 ke E3
R3. Specialization dari E6 ke E11
R4. Assignment dari E5 ke E2
R5. Serving dari E8 ke E5
R6. Triggering dari E8 ke E10
R7. Realization dari E4 ke E10
R8. Access dengan accessType=Write dari E7 ke E6
R9. Triggering dari E7 ke E9
R10. Triggering dari E9 ke E12
R11. Access dengan accessType=Write dari E12 ke E11
R12. Triggering dari E12 ke E15
R13. Triggering dari E15 ke E18
R14. Access dengan accessType=Write dari E18 ke E17
R15. Specialization dari E17 ke E11
R16. Serving dari E16 ke E15
R17. Association dari E14 ke R14
R18. Serving dari E13 ke E12
