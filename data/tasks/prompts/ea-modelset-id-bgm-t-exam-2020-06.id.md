Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 22 hubungan.
Judul: Exam 2020-06

Elemen:
E1. ApplicationInterface (tanpa label)
E2. BusinessInterface (tanpa label)
E3. BusinessRole "Customer"
E4. BusinessService "Payment Service"
E5. Node "local server"
E6. BusinessService "Migrate Address data"
E7. ApplicationComponent "Core Banking System" (di dalam E5)
E8. BusinessObject "Financial Transaction"
E9. BusinessProcess "Payment"
E10. ApplicationService "data access"
E11. DataObject "Account data" (di dalam E7)
E12. DataObject "Customer data" (di dalam E7)
E13. BusinessProcess "Data Migration"
E14. BusinessObject "Business Object"
E15. ApplicationService "Wire Transfer"
E16. ApplicationService "E-Payment"
E17. ApplicationComponent "Master data Management" (di dalam E5)
E18. BusinessProcess "Business Pocess"
E19. DataObject "Transaction data"
E20. ApplicationComponent "Banking App"
E21. BusinessService "Business Service"
E22. ApplicationInterface "Data access"

Hubungan:
R1. Realization dari E9 ke E4
R2. Serving dari E4 ke E2
R3. Realization dari E7 ke E15
R4. Realization dari E7 ke E16
R5. Serving dari E15 ke E9
R6. Serving dari E16 ke E9
R7. Realization dari E13 ke E6
R8. Serving dari E6 ke E3
R9. Assignment dari E3 ke E13
R10. Access dengan accessType=Write dari E9 ke E8
R11. Access dengan accessType=ReadWrite dari E7 ke E19
R12. Realization dari E19 ke E8
R13. Access dengan accessType=Write dari E7 ke E11
R14. Access dengan accessType=Write dari E7 ke E12
R15. Realization dari E7 ke E10
R16. Serving dari E10 ke E20
R17. Realization dari E7 ke E22
R18. Serving dari E22 ke E20
R19. Realization dari E5 ke E17
R20. Serving dari E2 ke E3
R21. Realization dari E20 ke E1
R22. Realization dari E1 ke E2
