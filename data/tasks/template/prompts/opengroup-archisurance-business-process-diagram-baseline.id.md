Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 14 hubungan.
Judul: Business Process Diagram (Baseline)

Elemen:
E1. BusinessActor "Customer"
E2. BusinessService "Policy Issuance Service"
E3. BusinessService "Claim Submission Service"
E4. BusinessProcess "Issue New Policy"
E5. BusinessProcess "Underwrite Risk" (di dalam E4)
E6. BusinessProcess "Produce Policy" (di dalam E4)
E7. BusinessProcess "Accept Policy" (di dalam E4)
E8. BusinessEvent "Request For Insurance Received"
E9. BusinessEvent "Claim Rejected"
E10. BusinessProcess "Handle Claim"
E11. BusinessProcess "Capture Information" (di dalam E10)
E12. BusinessProcess "Notify Additional Stakeholders" (di dalam E10)
E13. BusinessProcess "Validate" (di dalam E10)
E14. BusinessProcess "Investigate" (di dalam E10)
E15. BusinessProcess "Pay" (di dalam E10)
E16. BusinessEvent "Claim Received"
E17. OrJunction "OR junction" (di dalam E10)

Hubungan:
R1. Realization dari E10 ke E3
R2. Triggering dari E11 ke E12
R3. Triggering dari E12 ke E13
R4. Triggering dari E13 ke E14
R5. Triggering dari E14 ke E17
R6. Triggering dari E17 ke E15
R7. Triggering dari E17 ke E9
R8. Realization dari E4 ke E2
R9. Triggering dari E5 ke E6
R10. Triggering dari E6 ke E7
R11. Triggering dari E8 ke E5
R12. Triggering dari E16 ke E11
R13. Serving dari E2 ke E1
R14. Serving dari E3 ke E1
