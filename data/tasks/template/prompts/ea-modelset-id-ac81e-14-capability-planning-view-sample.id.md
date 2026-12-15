Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 13 hubungan.
Judul: 14 Capability Planning View - Sample

Elemen:
E1. Label "Capability Planning View - Sample"
E2. CourseOfAction "Digital Strategy"
E3. Label "Updated at 2021/04/12"
E4. Capability "Digital Customer Management"
E5. Grouping "Digital Customer Management Capability"
E6. BusinessService "Electronic Services" (di dalam E5)
E7. BusinessService "Self-Service" (di dalam E5)
E8. BusinessService "Customer Service" (di dalam E5)
E9. BusinessProcess "Business Process" (di dalam E5)
E10. BusinessProcess "Customer Service" (di dalam E5)
E11. Resource "Customer Support"
E12. BusinessActor "Customer Service Team" (di dalam E5)
E13. Grouping "Customer-Facing Applications" (di dalam E5)
E14. Resource "Customer-Facing Applications"
E15. ApplicationComponent "Portal Application" (di dalam E13)
E16. ApplicationComponent "ERP Application" (di dalam E13)
E17. ApplicationComponent "CRM Application" (di dalam E13)

Hubungan:
R1. Realization dari E4 ke E2
R2. Realization dari E5 ke E4
R3. Realization dari E9 ke E6
R4. Realization dari E9 ke E7
R5. Realization dari E10 ke E8
R6. Assignment dari E12 ke E10
R7. Realization dari E12 ke E11
R8. Serving dari E17 ke E10
R9. Serving dari E16 ke E9
R10. Serving dari E15 ke E9
R11. Realization dari E15 ke E14
R12. Assignment dari E11 ke E4
R13. Assignment dari E14 ke E4
