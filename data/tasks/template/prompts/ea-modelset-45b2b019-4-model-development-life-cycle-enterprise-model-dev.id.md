Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 25 elemen dan 28 hubungan.
Judul: 4. Model Development Life Cycle (Enterprise model development)

Elemen:
E1. Grouping "Delivery Train"
E2. BusinessProcess "Epic Backlog" (di dalam E1)
E3. BusinessProcess "Epic Backlog" (di dalam E1)
E4. BusinessProcess "Agile Development" (di dalam E1)
E5. BusinessProcess "User Acceptance Testing" (di dalam E1)
E6. BusinessProcess "Production Deployment" (di dalam E1)
E7. Grouping "Data Architecture"
E8. BusinessProcess "Data Modelling" (di dalam E7)
E9. BusinessProcess "Model Deployment"
E10. BusinessProcess "Iterative Data Architecture" (di dalam E7)
E11. BusinessFunction "Enrich/harvest Conceptual Model"
E12. BusinessFunction "Transform Conceptual to Enterprise Logical"
E13. BusinessFunction "Enhance Logical Model"
E14. BusinessFunction "Transform to Enterprise Physical"
E15. BusinessFunction "Promote to UAT Physical"
E16. BusinessFunction "Promote to Production"
E17. Grouping "Model LC"
E18. Grouping "Enterprise" (di dalam E17)
E19. Grouping "PreProduction" (di dalam E17)
E20. Grouping "Production" (di dalam E17)
E21. DataObject "Pre-Production Enterprise Physical Model" (di dalam E19)
E22. DataObject "Production Enterprise Physical Model" (di dalam E20)
E23. DataObject "Conceptual Model" (di dalam E18)
E24. DataObject "Enterprise Logical Model" (di dalam E18)
E25. DataObject "Enterprise Physical Model(s)" (di dalam E18)

Hubungan:
R1. Association dari E8 ke E13
R2. Association dari E8 ke E14
R3. Triggering dari E8 ke E4 "flow"
R4. Serving dari E8 ke E10
R5. Association dari E10 ke E11
R6. Association dari E10 ke E12
R7. Triggering dari E10 ke E8
R8. Triggering dari E4 ke E8 "rework"
R9. Serving dari E4 ke E5
R10. Triggering dari E5 ke E6 "flow"
R11. Triggering dari E5 ke E9
R12. Triggering dari E6 ke E9 "trigger"
R13. Serving dari E3 ke E8
R14. Serving dari E3 ke E4
R15. Triggering dari E2 ke E10
R16. Serving dari E2 ke E3
R17. Access dengan accessType=ReadWrite dari E11 ke E23
R18. Access dengan accessType=Read dari E12 ke E23
R19. Access dengan accessType=Write dari E12 ke E24
R20. Access dengan accessType=ReadWrite dari E13 ke E24
R21. Access dengan accessType=Read dari E14 ke E24
R22. Access dengan accessType=Write dari E14 ke E25
R23. Access dengan accessType=Write dari E15 ke E21
R24. Access dengan accessType=Read dari E15 ke E25
R25. Access dengan accessType=Read dari E16 ke E21
R26. Access dengan accessType=Write dari E16 ke E22
R27. Composition dari E9 ke E15 "part of"
R28. Composition dari E9 ke E16 "part of"
