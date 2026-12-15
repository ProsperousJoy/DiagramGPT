Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 23 hubungan.
Judul: Cora Guest Service

Elemen:
E1. BusinessRole "Guest"
E2. BusinessService "Guest Service"
E3. BusinessRole "Receptionist"
E4. BusinessObject "Menu"
E5. BusinessObject "Bill"
E6. BusinessProcess "Serve Guests"
E7. BusinessRole "Waiter"
E8. BusinessObject "Order"
E9. BusinessProcess "prepare Food"
E10. BusinessRole "Cook"
E11. ApplicationService "Billing Service"
E12. ApplicationService "Order Service"
E13. DataObject "Menu document"
E14. DataObject "Order data"
E15. ApplicationComponent "Restaurant Information System"
E16. DataObject "E-Bill"
E17. TechnologyService "Data Services"
E18. SystemSoftware "DBMS"
E19. Artifact "Order records"

Hubungan:
R1. Realization dari E6 ke E2
R2. Serving dari E2 ke E1
R3. Serving dari E11 ke E6
R4. Serving dari E12 ke E6
R5. Aggregation dari E6 ke E9
R6. Access dengan accessType=Write dari E6 ke E4
R7. Access dengan accessType=Write dari E6 ke E5
R8. Realization dari E15 ke E11
R9. Realization dari E15 ke E12
R10. Access dengan accessType=Access dari E14 ke E15
R11. Assignment dari E3 ke E6
R12. Assignment dari E7 ke E6
R13. Assignment dari E10 ke E9
R14. Access dengan accessType=Read dari E6 ke E8
R15. Realization dari E14 ke E8
R16. Realization dari E13 ke E4
R17. Access dengan accessType=ReadWrite dari E15 ke E16
R18. Realization dari E16 ke E5
R19. Access dengan accessType=ReadWrite dari E15 ke E13
R20. Realization dari E18 ke E17
R21. Serving dari E17 ke E15
R22. Access dengan accessType=ReadWrite dari E18 ke E19
R23. Realization dari E19 ke E14
