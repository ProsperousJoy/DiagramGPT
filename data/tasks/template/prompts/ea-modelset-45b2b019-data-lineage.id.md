Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 10 hubungan.
Judul: Data lineage

Elemen:
E1. BusinessObject "Conceptual Model"
E2. BusinessObject "Business Data Glossary"
E3. DataObject "Application Logical Model"
E4. DataObject "Enterprise Logical Model"
E5. BusinessObject "Semantic Layer"
E6. DataObject "Enterprise Physical Model"
E7. DataObject "Datamart Physical Model"
E8. DataObject "Application Physical Model"
E9. DataObject "DBMS Specific Enterprise Physical Model"

Hubungan:
R1. Association dari E7 ke E9 "lineage mapping"
R2. Specialization dari E9 ke E6 "subset of"
R3. Association dari E1 ke E2 "based on"
R4. Realization dari E3 ke E1 "derive"
R5. Association dari E2 ke E5 "based on"
R6. Realization dari E4 ke E1 "Transformed from"
R7. Association dari E4 ke E6 "Transformed into"
R8. Composition dari E4 ke E3
R9. Association dari E8 ke E6 "lineage"
R10. Association dari E5 ke E7 "access layer"
