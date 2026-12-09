Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 10 hubungan.
Judul: Customer & Loyalty Capability Diagram

Elemen:
E1. Capability "Customer & Loyalty"
E2. Capability "Customer Communication"
E3. Capability "Feedback & Complaint"
E4. Capability "Customer Profile Management"
E5. Capability "Loyalty"
E6. Capability "Marketing"
E7. BusinessProcess "Marketing & Customer Care"
E8. BusinessProcess "Customer Communications" (di dalam E7)
E9. BusinessProcess "Feedback & Compliant Management" (di dalam E7)
E10. BusinessProcess "Customer Profile Management" (di dalam E7)
E11. BusinessProcess "Loyalty Programs" (di dalam E7)
E12. BusinessProcess "Direct Marketing" (di dalam E7)

Hubungan:
R1. Realization dari E7 ke E1
R2. Triggering dari E8 ke E9
R3. Realization dari E8 ke E2
R4. Triggering dari E9 ke E10
R5. Realization dari E9 ke E3
R6. Triggering dari E10 ke E11
R7. Realization dari E10 ke E4
R8. Triggering dari E11 ke E12
R9. Realization dari E11 ke E5
R10. Realization dari E12 ke E6
