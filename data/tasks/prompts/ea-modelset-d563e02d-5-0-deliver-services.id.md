Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 7 hubungan.
Judul: 5.0 Deliver Services

Elemen:
E1. BusinessProcess "5.0 Deliver services"
E2. BusinessProcess "5.3 Deliver service to customer" (di dalam E1)
E3. BusinessProcess "5.3.1 Initiate service delivery" (di dalam E2)
E4. BusinessProcess "5.3.3 Complete service delivery" (di dalam E2)
E5. BusinessProcess "5.3.2 Execute service delivery" (di dalam E2)
E6. BusinessFunction "5.3.2.1 Analyze environment and customer needs" (di dalam E5)
E7. BusinessProcess "5.3.2.4 Identify changes" (di dalam E5)
E8. BusinessProcess "5.3.2.5 Obtain approval to proceed" (di dalam E5)
E9. BusinessProcess "5.3.2.6 Make build/buy solution" (di dalam E5)
E10. BusinessFunction "5.3.2.7 Deploy solution" (di dalam E5)
E11. BusinessProcess "5.3.2.2 Define solution" (di dalam E5)
E12. BusinessFunction "5.3.2.3 Validate solution" (di dalam E5)
E13. BusinessProcess "Software development process"
E14. BusinessFunction "Deployment" (di dalam E13)
E15. BusinessFunction "Testing" (di dalam E13)
E16. BusinessProcess "Design" (di dalam E13)
E17. BusinessFunction "Requirements" (di dalam E13)

Hubungan:
R1. Triggering dari E3 ke E5
R2. Triggering dari E5 ke E4
R3. Triggering dari E16 ke E15
R4. Specialization dari E14 ke E10
R5. Specialization dari E15 ke E12
R6. Triggering dari E15 ke E14
R7. Triggering dari E17 ke E16
