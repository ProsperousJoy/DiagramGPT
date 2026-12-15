Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 6 hubungan.
Judul: Value Stream / Capability Cross-Mapping Blueprint

Elemen:
E1. Label (tanpa label)
E2. Label (tanpa label)
E3. ValueStream "L1 Acquire Loan"
E4. ValueStream "L2 Receive Application" (di dalam E3)
E5. ValueStream "L2 Process Fee Payment" (di dalam E3)
E6. ValueStream "L2 Validate Application" (di dalam E3)
E7. ValueStream "L2 Approval Loan" (di dalam E3)
E8. ValueStream "L2 Issue Second Approval" (di dalam E3)
E9. ValueStream "L2 Issue Loan" (di dalam E3)
E10. Capability "L2 Agreement Structuring"
E11. Capability "Submission Maangement"
E12. Capability "Agreement/Payment Matching"
E13. Capability "L2 Cusotmer Information Management"
E14. Capability "L3 Agreement Definition"
E15. Capability "Work Queue Routing Management"
E16. Capability "Agreement File Management"
E17. Capability "Notification"

Hubungan:
R1. Triggering dari E7 ke E8
R2. Triggering dari E6 ke E7
R3. Triggering dari E5 ke E6
R4. Triggering dari E8 ke E9
R5. Triggering dari E4 ke E5
R6. Composition dari E10 ke E14
