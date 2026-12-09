Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 30 elemen dan 30 hubungan.
Judul: Metamodel View

Elemen:
E1. Grouping "Business Architecture"
E2. Grouping "BPMN" (di dalam E1)
E3. Label "Capability (Domain) - Capability (Group) - Capability (assignment)" (di dalam E1)
E4. BusinessEvent "Event" (di dalam E2)
E5. Capability "Capability" (di dalam E1)
E6. Label "assignment" (di dalam E1)
E7. BusinessProcess "Business Process" (di dalam E2)
E8. BusinessService "Business Service" (di dalam E1)
E9. Label "Business Capability" (di dalam E1)
E10. Label "Activity" (di dalam E2)
E11. BusinessActor "Business Actor" (di dalam E1)
E12. Grouping "Data Architecture"
E13. Grouping "Application Architecture"
E14. Grouping "Technology Architecture"
E15. ApplicationService "Application Service" (di dalam E13)
E16. ApplicationFunction "Application Function" (di dalam E14)
E17. Artifact "Artifact" (di dalam E12)
E18. DataObject "Data Object" (di dalam E12)
E19. Label "Technology Component" (di dalam E14)
E20. Label "Application" (di dalam E13)
E21. Label "Digital Output" (di dalam E12)
E22. BusinessObject "<<InformationObject>>" (di dalam E12)
E23. ApplicationComponent "Application Component" (di dalam E14)
E24. Label "1..n" (di dalam E12)
E25. BusinessObject "Business Object" (di dalam E12)
E26. Label "Technology Platform" (di dalam E14)
E27. Label "1:1" (di dalam E12)
E28. Label "Entity" (di dalam E12)
E29. Label "n..m" (di dalam E12)
E30. Label "Metamodel Diagram"

Hubungan:
R1. Line dari E20 ke E15
R2. Serving dari E15 ke E8
R3. Aggregation dari E15 ke E15
R4. Line dari E26 ke E23
R5. Assignment dari E23 ke E16
R6. Realization dari E16 ke E15
R7. Line dari E19 ke E16
R8. Line dari E28 ke E25
R9. Association dari E25 ke E25 "<<1To1>>"
R10. Association dari E25 ke E25
R11. Aggregation dari E25 ke E25
R12. Specialization dari E22 ke E25
R13. Aggregation dari E22 ke E25
R14. Association dari E18 ke E25
R15. Association dari E17 ke E25
R16. Line dari E21 ke E18
R17. Line dari E10 ke E7
R18. Access dengan accessType=ReadWrite dari E7 ke E17
R19. Realization dari E7 ke E5
R20. Triggering dari E7 ke E7
R21. Access dengan accessType=Write dari E7 ke E18
R22. Access dengan accessType=ReadWrite dari E7 ke E25
R23. Triggering dari E7 ke E4
R24. Composition dari E7 ke E7
R25. Composition dari E5 ke E5
R26. Line dari E9 ke E8
R27. Realization dari E8 ke E5
R28. Serving dari E8 ke E7
R29. Assignment dari E11 ke E7
R30. Association dari E11 ke E17
