Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 17 hubungan.
Judul: Application Usage Diagram

Elemen:
E1. BusinessProcess "Handle Claim"
E2. BusinessProcess "Capture Information" (di dalam E1)
E3. BusinessProcess "Notify Additional Stakeholders" (di dalam E1)
E4. BusinessProcess "Validate" (di dalam E1)
E5. BusinessProcess "Investigate" (di dalam E1)
E6. BusinessProcess "Pay" (di dalam E1)
E7. ApplicationService "Scanning"
E8. ApplicationService "Customer Administration"
E9. ApplicationService "Claims Administration"
E10. ApplicationService "Printing"
E11. ApplicationService "Payment"
E12. ApplicationComponent "Document Management System"
E13. ApplicationComponent "General CRM System"
E14. ApplicationComponent "Home & Away Policy Administration"
E15. ApplicationComponent "Home & Away Financial Application"

Hubungan:
R1. Triggering dari E2 ke E3
R2. Triggering dari E3 ke E4
R3. Triggering dari E4 ke E5
R4. Triggering dari E5 ke E6
R5. Serving dari E7 ke E2
R6. Serving dari E8 ke E2
R7. Serving dari E9 ke E3
R8. Serving dari E9 ke E4
R9. Serving dari E9 ke E5
R10. Serving dari E10 ke E4
R11. Serving dari E10 ke E6
R12. Serving dari E11 ke E6
R13. Realization dari E12 ke E7
R14. Realization dari E12 ke E10
R15. Realization dari E13 ke E8
R16. Realization dari E15 ke E11
R17. Realization dari E14 ke E9
