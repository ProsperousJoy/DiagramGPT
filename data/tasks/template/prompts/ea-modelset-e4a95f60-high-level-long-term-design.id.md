Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 36 hubungan.
Judul: High Level Long Term Design

Elemen:
E1. ApplicationComponent "Application"
E2. ApplicationComponent "Client Interface API"
E3. ApplicationComponent "In Process API"
E4. ApplicationComponent "Remote API"
E5. ApplicationComponent "Implementation API"
E6. ApplicationComponent "Distributed Request Evaluation" (di dalam E5)
E7. ApplicationComponent "Database Management" (di dalam E5)
E8. ApplicationComponent "Lambda Processing" (di dalam E5)
E9. ApplicationComponent "Indexing and Querying" (di dalam E5)
E10. ApplicationComponent "Wide Column Storage" (di dalam E5)
E11. ApplicationComponent "Structured Document Storage" (di dalam E5)
E12. ApplicationComponent "Binary Storage" (di dalam E5)
E13. ApplicationComponent "Graph & Relational Storage" (di dalam E5)
E14. ApplicationComponent "Key-Value Storage" (di dalam E5)
E15. ApplicationComponent "Data Persistence Interface" (di dalam E5)
E16. ApplicationComponent "Audit Logging" (di dalam E5)
E17. ApplicationComponent "Security Enforcement" (di dalam E15)
E18. ApplicationComponent "Distributed Consensus Management" (di dalam E5)
E19. ApplicationComponent "Replication" (di dalam E15)
E20. ApplicationComponent "In Memory Storage" (di dalam E15)
E21. ApplicationComponent "Backed Memory Storage" (di dalam E15)
E22. ApplicationComponent "Durable Disc Storage" (di dalam E15)
E23. ApplicationComponent "Disc Storage" (di dalam E15)

Hubungan:
R1. Serving dari E2 ke E1
R2. Realization dari E3 ke E2
R3. Realization dari E4 ke E2
R4. Serving dari E7 ke E6
R5. Serving dari E7 ke E3
R6. Triggering dari E7 ke E8
R7. Flow dari E7 ke E16
R8. Serving dari E14 ke E3
R9. Serving dari E14 ke E6
R10. Serving dari E14 ke E7
R11. Serving dari E14 ke E8
R12. Serving dari E14 ke E9
R13. Serving dari E14 ke E10
R14. Serving dari E14 ke E11
R15. Serving dari E14 ke E12
R16. Serving dari E14 ke E13
R17. Serving dari E14 ke E16
R18. Serving dari E9 ke E6
R19. Serving dari E9 ke E3
R20. Triggering dari E9 ke E8
R21. Serving dari E15 ke E14
R22. Serving dari E17 ke E16
R23. Serving dari E11 ke E6
R24. Serving dari E11 ke E3
R25. Serving dari E12 ke E6
R26. Serving dari E12 ke E3
R27. Serving dari E13 ke E6
R28. Serving dari E13 ke E3
R29. Serving dari E6 ke E4
R30. Serving dari E18 ke E7
R31. Serving dari E18 ke E19
R32. Serving dari E10 ke E6
R33. Serving dari E10 ke E3
R34. Serving dari E8 ke E3
R35. Flow dari E8 ke E9
R36. Serving dari E8 ke E6
