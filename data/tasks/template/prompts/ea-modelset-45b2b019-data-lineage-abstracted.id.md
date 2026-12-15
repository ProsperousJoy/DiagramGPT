Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 13 hubungan.
Judul: Data lineage Abstracted

Elemen:
E1. BusinessObject "Business Data Glossary"
E2. Label "The lineage from source systems to the BDG and semantic layer relates business terms to physical artefacts"
E3. BusinessObject "Conceptual Model"
E4. Label "Business use business terms as defined in the BDG to access the analytical layer"
E5. DataObject "Enterprise Logical Model"
E6. DataObject "Analytical Logical Model"
E7. BusinessRole "Business Role"
E8. DataObject "Application Physical Model"
E9. DataObject "DBMS Specific Enterprise Physical Model"
E10. DataObject "Analytical Physical Model"
E11. DataObject "Datamart Physical Model"
E12. BusinessObject "Semantic Layer"
E13. Label "A lineage from source systems to analytical layer trace data flows"

Hubungan:
R1. Association dari E9 ke E5 "derived lineage"
R2. Association dari E9 ke E10 "ETL lineage"
R3. Association dari E3 ke E1 "based on"
R4. Association dari E1 ke E12 "based on"
R5. Association dari E1 ke E8 "lineage/reference"
R6. Realization dari E5 ke E3 "Transformed from"
R7. Association dari E5 ke E6 "lineage"
R8. Association dari E8 ke E5 "lineage"
R9. Association dari E8 ke E9 "lineage"
R10. Association dari E12 ke E11 "access layer"
R11. Association dari E10 ke E6 "Transformed into"
R12. Association dari E10 ke E11 "ETL lineage"
R13. Access dengan accessType=Write dari E7 ke E12
