Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 13 hubungan.
Judul: System Context: Cloud Native Applications

Elemen:
E1. BusinessActor "Customer"
E2. Requirement "10,000 Concurrent Users"
E3. Requirement "Sub-second Response Time"
E4. Requirement "Availability SLA mismatch"
E5. Location "Hybrid Cloud"
E6. Location "Other Provider Cloud"
E7. TechnologyService "Cloud Native Application"
E8. BusinessService "Payment Service"
E9. BusinessService "Cloud Delivery Service" (di dalam E6)
E10. Requirement "Internet"
E11. Constraint "Offline Process"
E12. Location "Private Cloud"
E13. Requirement "Available 24/7"
E14. BusinessService "ERP"
E15. Constraint "Secure Connection"

Hubungan:
R1. Serving dari E9 ke E7
R2. Serving dari E7 ke E1
R3. Association dari E2 ke E1
R4. Association dari E4 ke E6
R5. Association dari E11 ke E9
R6. Association dari E13 ke E5
R7. Association dari E1 ke E3
R8. Association dari E3 ke E7
R9. Association dari E10 ke E8
R10. Association dari E10 ke E6
R11. Association dari E15 ke E12
R12. Serving dari E14 ke E7
R13. Serving dari E8 ke E7
