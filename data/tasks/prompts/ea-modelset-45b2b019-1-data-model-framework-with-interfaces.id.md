Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 15 hubungan.
Judul: 1. Data Model Framework - with interfaces

Elemen:
E1. Grouping "Business Layer"
E2. BusinessObject "Conceptual Model" (di dalam E1)
E3. BusinessObject "Business Data Glossary" (di dalam E1)
E4. Grouping "Enteprise Layer"
E5. DataObject "Message Model" (di dalam E4)
E6. DataObject "Enterprise Logical Model" (di dalam E4)
E7. DataObject "Analytical Logical Model" (di dalam E4)
E8. DataObject "Enterprise Physical Model" (di dalam E4)
E9. DataObject "Analytical Physical Model" (di dalam E4)
E10. Grouping "Application,Layer"
E11. DataObject "Interface Model" (di dalam E10)
E12. DataObject "Application Logical Model" (di dalam E10)
E13. Grouping "Implementation Layer"
E14. DataObject "Message Schema Model" (di dalam E13)
E15. DataObject "Application Physical Model" (di dalam E13)
E16. DataObject "DBMS Specific Enterprise Physical Model" (di dalam E13)
E17. DataObject "Datamart Physical Model" (di dalam E13)
E18. Artifact "Payload Schema" (di dalam E13)
E19. Artifact "DBMS DDL" (di dalam E13)
E20. Artifact "DBMS DDL" (di dalam E13)
E21. Artifact "Datamart DDL" (di dalam E13)
E22. Artifact "Datamart load script" (di dalam E13)

Hubungan:
R1. Realization dari E5 ke E2 "Transformed from"
R2. Realization dari E6 ke E2 "Transformed from"
R3. Association dari E6 ke E8 "Transformed into"
R4. Composition dari E6 ke E12
R5. Specialization dari E7 ke E6 "Derived from"
R6. Association dari E9 ke E7 "Transformed into"
R7. Association dari E2 ke E3 "based on"
R8. Realization dari E20 ke E16 "Generated from"
R9. Realization dari E18 ke E14 "Generated from"
R10. Specialization dari E16 ke E8 "subset of"
R11. Specialization dari E17 ke E9 "subset of"
R12. Realization dari E21 ke E17 "Generated from"
R13. Realization dari E22 ke E9 "Generated from"
R14. Realization dari E19 ke E15 "Generated from"
R15. Realization dari E12 ke E2 "derive"
