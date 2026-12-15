Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 26 hubungan.
Judul: 1. Data Model Hierarchy with Interfaces

Elemen:
E1. Grouping "Business Layer"
E2. Label "The Enterprise Data Model is an integrated view of all the data in use by the organization in its day to day operations." (di dalam E1)
E3. Label "The Conceptual Data Model describes the organization from a business perspective"
E4. BusinessObject "Conceptual Model" (di dalam E1)
E5. Grouping "Enteprise Layer"
E6. Label "Analyitcal models are focussed on the information use of data"
E7. DataObject "Message Model" (di dalam E5)
E8. DataObject "Enterprise Logical Model" (di dalam E5)
E9. DataObject "Analytical Logical Model" (di dalam E5)
E10. Label "The Message Model is used to describe internal and external facing messages and is equivalent to the canonical model"
E11. DataObject "Enterprise Physical Model" (di dalam E5)
E12. DataObject "Analytical Physical Model" (di dalam E5)
E13. Grouping "Application,Layer"
E14. Label "Application models are application specific operational models. The Interface model define interfaces"
E15. DataObject "Interface Model" (di dalam E13)
E16. DataObject "Application Logical Model" (di dalam E13)
E17. Label "Datamarts are built for specific business use cases"
E18. Grouping "Implementation Layer"
E19. DataObject "DBMS Specific Enterprise Physical Model" (di dalam E18)
E20. DataObject "Message Schema Model" (di dalam E18)
E21. DataObject "Application Physical Model" (di dalam E18)
E22. DataObject "Datamart Physical Model" (di dalam E18)
E23. DataObject "Interface Specification" (di dalam E18)
E24. Artifact "Datamart load script" (di dalam E18)
E25. Artifact "Payload Schema" (di dalam E18)
E26. Artifact "Inteface Model" (di dalam E18)
E27. Artifact "DBMS DDL" (di dalam E18)
E28. Artifact "DBMS DDL" (di dalam E18)
E29. Artifact "Datamart DDL" (di dalam E18)

Hubungan:
R1. Realization dari E7 ke E4 "Transformed from"
R2. Line dari E7 ke E10
R3. Aggregation dari E7 ke E20
R4. Realization dari E8 ke E4 "Transformed from"
R5. Association dari E8 ke E11 "Transformed into"
R6. Composition dari E8 ke E16
R7. Line dari E8 ke E2
R8. Specialization dari E9 ke E8 "Derived from"
R9. Line dari E9 ke E6
R10. Association dari E12 ke E9 "Transformed into"
R11. Line dari E4 ke E3
R12. Realization dari E28 ke E19 "Generated from"
R13. Realization dari E25 ke E20 "Generated from"
R14. Specialization dari E19 ke E11 "subset of"
R15. Specialization dari E22 ke E12 "subset of"
R16. Realization dari E29 ke E22 "Generated from"
R17. Realization dari E24 ke E12 "Generated from"
R18. Realization dari E27 ke E21 "Generated from"
R19. Aggregation dari E23 ke E20
R20. Aggregation dari E26 ke E25
R21. Realization dari E26 ke E23
R22. Realization dari E16 ke E4 "derive"
R23. Association dari E16 ke E21 "derived"
R24. Association dari E15 ke E23 "derived"
R25. Realization dari E15 ke E4 "derive"
R26. Line dari E17 ke E22
