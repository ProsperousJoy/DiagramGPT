Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 27 elemen dan 22 hubungan.
Judul: Detailed Architecture - Business

Elemen:
E1. Product "Data Station"
E2. BusinessService "Metadata Service" (di dalam E1)
E3. Product "Station Directory"
E4. BusinessRole "Train Dispatcher"
E5. DataObject "Data Station Metadata" (di dalam E2)
E6. BusinessInterface "API" (di dalam E2)
E7. BusinessService "Data Storage Service"
E8. ApplicationComponent "Metadata Bank" (di dalam E7)
E9. DataObject "Data Storage Service Metadata" (di dalam E8)
E10. BusinessInterface "Data Storage Interface" (di dalam E1)
E11. BusinessService "Data Interaction Service" (di dalam E1)
E12. BusinessService "Train Validation Service" (di dalam E11)
E13. Product "Data Train"
E14. DataObject "Dataset Metadata" (di dalam E8)
E15. BusinessRole "Train Owner"
E16. BusinessInterface "Data Interaction Interface" (di dalam E1)
E17. Representation "Train Metadata" (di dalam E13)
E18. Representation "Train Process Metadata" (di dalam E13)
E19. BusinessInterface "Query Interface" (di dalam E11)
E20. BusinessService "Consent Service" (di dalam E12)
E21. BusinessProcess "Billing" (di dalam E1)
E22. BusinessInterface "Container Environment" (di dalam E11)
E23. ApplicationComponent "Data Bank" (di dalam E7)
E24. BusinessProcess "Train Process" (di dalam E13)
E25. Product "Data Gateway"
E26. BusinessActor "PHT Authority"
E27. BusinessRole "Data Authority"

Hubungan:
R1. Access dengan accessType=Write dari E6 ke E5
R2. Association dari E20 ke E25
R3. Association dari E21 ke E11
R4. Association dari E21 ke E10
R5. Assignment dari E16 ke E11
R6. Assignment dari E16 ke E2
R7. Assignment dari E10 ke E11
R8. Serving dari E10 ke E7
R9. Assignment dari E10 ke E2
R10. Serving dari E13 ke E16
R11. Aggregation dari E17 ke E18
R12. Association dari E18 ke E24
R13. Serving dari E3 ke E16
R14. Association dari E27 ke E25
R15. Association dari E15 ke E13
R16. Association dari E4 ke E13 "dispatches"
R17. Association dari E4 ke E3
R18. Association dari E26 ke E13 "validates"
R19. Association dari E26 ke E25 "validates"
R20. Association dari E26 ke E1 "validates"
R21. Association dari E26 ke E3 "validates"
R22. Association dari E14 ke E23
