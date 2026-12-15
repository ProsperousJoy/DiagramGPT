Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 18 hubungan.
Judul: Requirements Realization Diagram

Elemen:
E1. Requirement "Shared Back Office Application for All Products"
E2. Requirement "Support for Policy Administration"
E3. Requirement "Support for Financial Transactions"
E4. Requirement "CRM Data Should Be Maintained Centrally"
E5. BusinessProcess "Issue New Policy"
E6. BusinessProcess "Handle Claim"
E7. ApplicationService "Policy Administration Services"
E8. ApplicationService "Financial Services"
E9. ApplicationService "CRM Data Access"
E10. ApplicationComponent "ArchiSurance Back Office Suite"
E11. ApplicationComponent "General CRM System"
E12. Device "ArchiSurance General-Purpose Server Cluster"
E13. Device "ArchiSurance Back-Up Server Cluster"
E14. Device "FO General-Purpose Server"
E15. Artifact "Back Office Suite Implementation"
E16. Artifact "CRM System Implementation"

Hubungan:
R1. Realization dari E10 ke E8
R2. Realization dari E10 ke E7
R3. Realization dari E16 ke E11
R4. Realization dari E15 ke E10
R5. Realization dari E11 ke E9
R6. Serving dari E7 ke E6
R7. Realization dari E7 ke E2
R8. Serving dari E7 ke E5
R9. Assignment dari E14 ke E16
R10. Serving dari E8 ke E6
R11. Realization dari E8 ke E3
R12. Assignment dari E12 ke E15
R13. Assignment dari E13 ke E15
R14. Aggregation dari E1 ke E2
R15. Aggregation dari E1 ke E3
R16. Serving dari E9 ke E6
R17. Serving dari E9 ke E10
R18. Realization dari E9 ke E4
