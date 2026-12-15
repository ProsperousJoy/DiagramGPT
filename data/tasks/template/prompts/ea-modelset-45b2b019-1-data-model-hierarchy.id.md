Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 21 hubungan.
Judul: 1. Data Model Hierarchy

Elemen:
E1. Grouping "Business Layer"
E2. Label "The Enterprise Data Model is an integrated view of all the data in use by the organization in its day to day operations." (di dalam E1)
E3. Label "The Conceptual Data Model describes the organization from a business perspective"
E4. BusinessObject "Conceptual Model" (di dalam E1)
E5. Grouping "Enteprise Layer"
E6. DataObject "Message Model" (di dalam E5)
E7. DataObject "Enterprise Logical Model" (di dalam E5)
E8. DataObject "Analytical Logical Model" (di dalam E5)
E9. Label "Analyitcal models are focussed on the information use of data"
E10. Label "The Message Model is used to describe internal and external facing messages and is equivalent to the canonical model"
E11. DataObject "Enterprise Physical Model" (di dalam E5)
E12. DataObject "Analytical Physical Model" (di dalam E5)
E13. Grouping "Application,Layer"
E14. Label "Application models are application specific operational models."
E15. DataObject "Application Logical Model" (di dalam E13)
E16. Label "Datamarts are built for specific business use cases"
E17. Grouping "Implementation Layer"
E18. DataObject "DBMS Specific Enterprise Physical Model" (di dalam E17)
E19. DataObject "Message Schema Model" (di dalam E17)
E20. DataObject "Application Physical Model" (di dalam E17)
E21. DataObject "Datamart Physical Model" (di dalam E17)
E22. Artifact "Datamart DDL" (di dalam E17)
E23. Artifact "Datamart load script" (di dalam E17)
E24. Artifact "Payload Schema" (di dalam E17)
E25. Artifact "DBMS DDL" (di dalam E17)
E26. Artifact "DBMS DDL" (di dalam E17)

Hubungan:
R1. Realization dari E6 ke E4 "Transformed from"
R2. Line dari E6 ke E10
R3. Aggregation dari E6 ke E19
R4. Realization dari E7 ke E4 "Transformed from"
R5. Association dari E7 ke E11 "Transformed into"
R6. Composition dari E7 ke E15
R7. Line dari E7 ke E2
R8. Specialization dari E8 ke E7 "Derived from"
R9. Line dari E8 ke E9
R10. Association dari E12 ke E8 "Transformed into"
R11. Line dari E4 ke E3
R12. Realization dari E26 ke E18 "Generated from"
R13. Realization dari E24 ke E19 "Generated from"
R14. Specialization dari E18 ke E11 "subset of"
R15. Specialization dari E21 ke E12 "subset of"
R16. Realization dari E22 ke E21 "Generated from"
R17. Realization dari E23 ke E12 "Generated from"
R18. Realization dari E25 ke E20 "Generated from"
R19. Realization dari E15 ke E4 "derive"
R20. Association dari E15 ke E20 "derived"
R21. Line dari E16 ke E21
