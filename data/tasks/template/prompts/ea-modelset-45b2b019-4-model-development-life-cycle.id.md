Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 32 hubungan.
Judul: 4. Model Development Life Cycle

Elemen:
E1. Grouping "Delivery Train"
E2. BusinessProcess "Epic Backlog" (di dalam E1)
E3. BusinessProcess "Sprint Scoping" (di dalam E1)
E4. BusinessProcess "Agile Development" (di dalam E1)
E5. BusinessProcess "QA" (di dalam E1)
E6. BusinessProcess "User Acceptance Testing" (di dalam E1)
E7. BusinessProcess "Production Deployment" (di dalam E1)
E8. AndJunction "Junction" (di dalam E1)
E9. Grouping "Data Architecture"
E10. BusinessProcess "Iterative Data Architecture" (di dalam E9)
E11. BusinessProcess "Data Modelling" (di dalam E9)
E12. BusinessProcess "Model Deployment"
E13. Label "Short term fine grain" (di dalam E9)
E14. Label "Long term coarse grain" (di dalam E9)
E15. BusinessFunction "Enrich/harvest Conceptual Model"
E16. BusinessFunction "Transform Conceptual to Enterprise Logical"
E17. BusinessFunction "Enhance Logical Model"
E18. BusinessFunction "Transform to Enterprise Physical"
E19. BusinessFunction "Promote to UAT Physical"
E20. BusinessFunction "Promote to Production"
E21. Grouping "Model LC"
E22. Grouping "Enterprise" (di dalam E21)
E23. Grouping "PreProduction" (di dalam E21)
E24. Grouping "Production" (di dalam E21)
E25. DataObject "Pre-Production Enterprise Physical Model" (di dalam E23)
E26. DataObject "Production Enterprise Physical Model" (di dalam E24)
E27. DataObject "Conceptual Model" (di dalam E22)
E28. DataObject "Enterprise Logical Model" (di dalam E22)
E29. DataObject "Enterprise Physical Model(s)" (di dalam E22)

Hubungan:
R1. Association dari E11 ke E17
R2. Association dari E11 ke E18
R3. Serving dari E11 ke E10
R4. Triggering dari E11 ke E4 "flow"
R5. Association dari E10 ke E15
R6. Triggering dari E10 ke E11
R7. Association dari E10 ke E16
R8. Serving dari E10 ke E10
R9. Triggering dari E4 ke E5 "flow"
R10. Triggering dari E4 ke E11 "rework"
R11. Triggering dari E5 ke E3 "next cycle"
R12. Triggering dari E5 ke E6
R13. Serving dari E5 ke E4 "rework"
R14. Triggering dari E6 ke E7 "flow"
R15. Triggering dari E6 ke E12
R16. Triggering dari E6 ke E8
R17. Triggering dari E7 ke E12 "trigger"
R18. Triggering dari E2 ke E3
R19. Serving dari E2 ke E10
R20. Triggering dari E3 ke E11
R21. Access dengan accessType=ReadWrite dari E15 ke E27
R22. Access dengan accessType=Read dari E16 ke E27
R23. Access dengan accessType=Write dari E16 ke E28
R24. Access dengan accessType=ReadWrite dari E17 ke E28
R25. Access dengan accessType=Read dari E18 ke E28
R26. Access dengan accessType=Write dari E18 ke E29
R27. Access dengan accessType=Write dari E19 ke E25
R28. Access dengan accessType=Read dari E19 ke E29
R29. Access dengan accessType=Read dari E20 ke E25
R30. Access dengan accessType=Write dari E20 ke E26
R31. Composition dari E12 ke E19 "part of"
R32. Composition dari E12 ke E20 "part of"
