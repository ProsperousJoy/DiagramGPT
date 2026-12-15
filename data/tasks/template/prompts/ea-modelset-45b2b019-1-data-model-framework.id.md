Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 17 hubungan.
Judul: 1. Data Model Framework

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
E11. DataObject "Application Logical Model" (di dalam E10)
E12. Grouping "Implementation Layer"
E13. DataObject "Message Schema Model" (di dalam E12)
E14. DataObject "Application Physical Model" (di dalam E12)
E15. DataObject "DBMS Specific Enterprise Physical Model" (di dalam E12)
E16. DataObject "Datamart Physical Model" (di dalam E12)
E17. Artifact "Payload Schema" (di dalam E12)
E18. Artifact "DBMS DDL" (di dalam E12)
E19. Artifact "DBMS DDL" (di dalam E12)
E20. Artifact "Datamart DDL" (di dalam E12)
E21. Artifact "Datamart load script" (di dalam E12)

Hubungan:
R1. Realization dari E5 ke E2 "Transformed from"
R2. Association dari E5 ke E13 "derived"
R3. Realization dari E6 ke E2 "Transformed from"
R4. Association dari E6 ke E8 "Transformed into"
R5. Composition dari E6 ke E11
R6. Specialization dari E7 ke E6 "Derived from"
R7. Association dari E9 ke E7 "Transformed into"
R8. Association dari E2 ke E3 "based on"
R9. Realization dari E19 ke E15 "Generated from"
R10. Realization dari E17 ke E13 "Generated from"
R11. Specialization dari E15 ke E8 "subset of"
R12. Specialization dari E16 ke E9 "subset of"
R13. Realization dari E20 ke E16 "Generated from"
R14. Realization dari E21 ke E9 "Generated from"
R15. Realization dari E18 ke E14 "Generated from"
R16. Realization dari E11 ke E2 "derive"
R17. Association dari E11 ke E14 "derived"
