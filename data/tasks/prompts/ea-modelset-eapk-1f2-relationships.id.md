Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 24 elemen dan 27 hubungan.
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
E11. Grouping "Group"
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
R1. Influence dari E22 ke E23
R2. Assignment dari E4 ke E3
R3. Triggering dari E4 ke E5
R4. Serving dari E14 ke E4
R5. Flow dari E13 ke E14
R6. Access dengan accessType=Access dari E13 ke E17
R7. Access dengan accessType=Access dari E14 ke E17
R8. Triggering dari E5 ke E7
R9. Triggering dari E7 ke E1
R10. Triggering dari E7 ke E9
R11. Composition dari E12 ke E16
R12. Association dari E5 ke E12
R13. Realization dari E12 ke E15
R14. Aggregation dari E2 ke E3
R15. Line dari E16 ke E18
R16. Specialization dari E10 ke E3
R17. Triggering dari E1 ke E8
R18. Triggering dari E8 ke E6
R19. Triggering dari E9 ke E8
R20. Association dari E12 ke E14
R21. Access dengan accessType=Access dari E16 ke E17
R22. Access dengan accessType=Access dari E12 ke E17
R23. Serving dari E15 ke E16
R24. Serving dari E14 ke E15
R25. Realization dari E19 ke E14
R26. Assignment dari E21 ke E19
R27. Composition dari E24 ke E21
