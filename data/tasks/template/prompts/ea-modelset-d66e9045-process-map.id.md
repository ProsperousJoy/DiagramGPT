Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 27 elemen dan 30 hubungan.
Judul: Process Map

Elemen:
E1. BusinessRole "Data Consumer"
E2. BusinessRole "Deputy Data Subject"
E3. BusinessRole "Identity Provider"
E4. BusinessRole "Data Mapper"
E5. BusinessRole "Data Discoverer"
E6. BusinessInteraction "Subscribe to Data Change"
E7. BusinessInteraction "Request Subscription to Data" (di dalam E6)
E8. BusinessInteraction "Locate Data Provider" (di dalam E6)
E9. BusinessInteraction "Transform to DP Data" (di dalam E6)
E10. BusinessProcess "Register Data Subscription" (di dalam E6)
E11. BusinessRole "Data Notifier"
E12. BusinessInteraction "Notify Data Change"
E13. BusinessInteraction "Publish Data Change" (di dalam E12)
E14. BusinessProcess "Look up Subscribers" (di dalam E12)
E15. BusinessInteraction "Transform to DC Data" (di dalam E12)
E16. BusinessInteraction "Notify Subscribers" (di dalam E12)
E17. BusinessRole "Data Provider"
E18. BusinessInteraction "Provide Data to DC"
E19. BusinessProcess "Authorize DC to Access Data" (di dalam E18)
E20. BusinessInteraction "Consent Data Provision to DC" (di dalam E18)
E21. BusinessProcess "Gather Data" (di dalam E18)
E22. BusinessProcess "Deliver Data to DC" (di dalam E18)
E23. BusinessRole "Data Owner"
E24. BusinessInteraction "Publish DP Capability"
E25. BusinessInteraction "Publish Supported Data" (di dalam E24)
E26. BusinessInteraction "Transform Data" (di dalam E24)
E27. BusinessProcess "Register DP Capability" (di dalam E24)

Hubungan:
R1. Assignment dari E1 ke E7
R2. Assignment dari E1 ke E16
R3. Assignment dari E17 ke E13
R4. Assignment dari E17 ke E19
R5. Assignment dari E17 ke E20
R6. Assignment dari E17 ke E21
R7. Assignment dari E17 ke E22
R8. Assignment dari E11 ke E9
R9. Assignment dari E11 ke E8
R10. Assignment dari E11 ke E10
R11. Assignment dari E11 ke E7
R12. Assignment dari E11 ke E14
R13. Assignment dari E11 ke E13
R14. Assignment dari E11 ke E15
R15. Assignment dari E11 ke E16
R16. Flow dari E25 ke E26
R17. Flow dari E26 ke E27
R18. Flow dari E9 ke E10
R19. Flow dari E8 ke E9
R20. Flow dari E7 ke E8
R21. Flow dari E14 ke E15
R22. Flow dari E15 ke E16
R23. Flow dari E13 ke E14
R24. Assignment dari E4 ke E9
R25. Assignment dari E5 ke E8
R26. Assignment dari E4 ke E15
R27. Flow dari E19 ke E20
R28. Flow dari E20 ke E21
R29. Flow dari E21 ke E22
R30. Assignment dari E23 ke E20
