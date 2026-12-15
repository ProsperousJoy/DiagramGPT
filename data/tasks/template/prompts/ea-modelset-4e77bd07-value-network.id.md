Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 9 hubungan.
Judul: Value Network

Elemen:
E1. BusinessRole "Deputy Data Subject"
E2. BusinessRole "Data Provider"
E3. BusinessRole "Data Consumer"
E4. BusinessFunction "Evidence Management" (di dalam E2)
E5. BusinessFunction "Cross-Border Procedure Provision" (di dalam E3)
E6. BusinessFunction "Cross-Border Evidence Provision" (di dalam E2)
E7. BusinessFunction "Cross-Border Evidence Access" (di dalam E3)
E8. BusinessFunction "Data Register Management" (di dalam E2)
E9. BusinessFunction "Service Delivery" (di dalam E3)
E10. BusinessFunction "Evidence Notification" (di dalam E2)
E11. BusinessFunction "Cross-Border Event Processing" (di dalam E3)
E12. BusinessRole "DAE Governor"
E13. BusinessFunction "Data Governance" (di dalam E12)

Hubungan:
R1. Flow dari E7 ke E13
R2. Flow dari E7 ke E9
R3. Flow dari E7 ke E6 "Evidence Request"
R4. Flow dari E5 ke E7
R5. Flow dari E6 ke E13
R6. Flow dari E6 ke E7 "Evidence"
R7. Flow dari E10 ke E11 "Data Notification"
R8. Flow dari E1 ke E5 "Service Request"
R9. Flow dari E1 ke E4 "Evidence"
