Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 4 hubungan.
Judul: TOOP Value Network

Elemen:
E1. BusinessRole "Deputy Data Subject"
E2. BusinessRole "Data Provider"
E3. BusinessRole "Data Consumer"
E4. BusinessFunction "Evidence Management" (di dalam E2)
E5. BusinessFunction "Cross-Border Procedure Provision" (di dalam E3)
E6. BusinessFunction "Cross-Border Evidence Provision" (di dalam E2)
E7. BusinessFunction "Data Register Management" (di dalam E2)
E8. BusinessFunction "Service Delivery" (di dalam E3)
E9. BusinessFunction "Evidence Notification" (di dalam E2)
E10. BusinessFunction "Cross-Border Event Processing" (di dalam E3)
E11. BusinessRole "DAE Governor"
E12. BusinessFunction "Data Governance" (di dalam E11)

Hubungan:
R1. Flow dari E6 ke E12
R2. Flow dari E9 ke E10 "Data Notification"
R3. Flow dari E1 ke E4 "Evidence"
R4. Flow dari E1 ke E5 "Service Request"
