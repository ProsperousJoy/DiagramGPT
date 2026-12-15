Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 14 hubungan.
Judul: Data lineage 2

Elemen:
E1. BusinessObject "Conceptual Model"
E2. BusinessObject "Business Data Glossary"
E3. DataObject "Enterprise Logical Model"
E4. DataObject "Analytical Logical Model"
E5. DataObject "Application Logical Model"
E6. DataObject "Enterprise Physical Model"
E7. DataObject "Analytical Physical Model"
E8. DataObject "Application Physical Model"
E9. DataObject "DBMS Specific Enterprise Physical Model"
E10. BusinessRole "Business Role"
E11. DataObject "Datamart Physical Model"
E12. BusinessObject "Semantic Layer"

Hubungan:
R1. Specialization dari E11 ke E7 "subset of"
R2. Specialization dari E9 ke E6 "subset of"
R3. Association dari E9 ke E3 "derived lineage"
R4. Association dari E1 ke E2 "based on"
R5. Association dari E5 ke E3 "lineage"
R6. Association dari E2 ke E12 "based on"
R7. Association dari E3 ke E6 "Transformed into"
R8. Realization dari E3 ke E1 "Transformed from"
R9. Association dari E3 ke E4 "lineage"
R10. Association dari E8 ke E3 "lineage"
R11. Association dari E12 ke E11 "access layer"
R12. Specialization dari E4 ke E3 "Derived from"
R13. Association dari E7 ke E4 "Transformed into"
R14. Access dengan accessType=Write dari E10 ke E12
