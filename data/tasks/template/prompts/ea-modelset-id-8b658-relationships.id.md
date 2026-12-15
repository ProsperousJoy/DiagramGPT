Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 24 elemen dan 28 hubungan.
Judul: Relationships

Elemen:
E1. BusinessProcess "Business Process B"
E2. BusinessCollaboration "Business Collaboration"
E3. BusinessRole "Business Role A"
E4. BusinessActor "Business Actor"
E5. BusinessProcess "Business Process A"
E6. BusinessProcess "Business Process D"
E7. AndJunction "Junction"
E8. OrJunction "Junction"
E9. BusinessProcess "Business Process C"
E10. BusinessRole "Business Role B"
E11. Container "Group"
E12. ApplicationComponent "Application Component B"
E13. ApplicationCollaboration "Application Collaboration"
E14. ApplicationComponent "Application Component A"
E15. ApplicationService "Application Service A" (di dalam E11)
E16. ApplicationComponent "Application Component C"
E17. DataObject "Data Object"
E18. Label "Teste"
E19. Artifact "Deploy A"
E20. Grouping "Grouping"
E21. Device "Device A"
E22. Driver "Driver" (di dalam E20)
E23. Goal "Goal" (di dalam E20)
E24. Node "Node A"

Hubungan:
R1. Assignment dari E4 ke E3
R2. Triggering dari E4 ke E5
R3. Aggregation dari E2 ke E3
R4. Triggering dari E5 ke E7
R5. Association dari E5 ke E12
R6. Access dengan accessType=Read dari E14 ke E17
R7. Serving dari E14 ke E4
R8. Serving dari E14 ke E15
R9. Access dengan accessType=Write dari E13 ke E17
R10. Flow dari E13 ke E14
R11. Association dari E17 ke R10
R12. Triggering dari E7 ke E1
R13. Triggering dari E7 ke E9
R14. Triggering dari E1 ke E8
R15. Triggering dari E9 ke E8
R16. Composition dari E12 ke E16
R17. Access dengan accessType=ReadWrite dari E12 ke E17
R18. Realization dari E12 ke E15
R19. Association dengan isDirected=true dari E12 ke E14
R20. Line dari E16 ke E18
R21. Access dengan accessType=Access dari E16 ke E17
R22. Influence dari E22 ke E23
R23. Specialization dari E10 ke E3
R24. Triggering dari E8 ke E6
R25. Serving dari E15 ke E16
R26. Realization dari E19 ke E14
R27. Assignment dari E21 ke E19
R28. Composition dari E24 ke E21
