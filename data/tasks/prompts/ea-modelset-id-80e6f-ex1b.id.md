Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 15 hubungan.
Judul: ex1b

Elemen:
E1. ApplicationInterface "Web Front-End"
E2. ApplicationService "Enter Porfolio Updates"
E3. ApplicationService "Access Portfolio Information"
E4. ApplicationService "Access Invoice Information"
E5. ApplicationService "Claim Status"
E6. ApplicationService "Claim Submission"
E7. ApplicationComponent "VERSA-CLAIM"
E8. ApplicationCollaboration "Claims"
E9. ApplicationComponent "P-ADMIN"
E10. ApplicationCollaboration "Administration"
E11. ApplicationComponent "Online Insurance Porfolio and Claims Management"

Hubungan:
R1. Triggering dari E1 ke E2
R2. Triggering dari E1 ke E3
R3. Triggering dari E1 ke E4
R4. Triggering dari E1 ke E5
R5. Triggering dari E1 ke E6
R6. Realization dari E8 ke E5
R7. Realization dari E8 ke E6
R8. Aggregation dari E8 ke E7
R9. Aggregation dari E8 ke E11
R10. Realization dari E10 ke E4
R11. Realization dari E10 ke E3
R12. Realization dari E10 ke E2
R13. Aggregation dari E10 ke E11
R14. Aggregation dari E10 ke E9
R15. Composition dari E11 ke E1
