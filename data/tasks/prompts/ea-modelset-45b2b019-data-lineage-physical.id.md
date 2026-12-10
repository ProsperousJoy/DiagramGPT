Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 18 hubungan.
Judul: Data lineage physical

Elemen:
E1. DataObject "Application Physical Model"
E2. DataObject "DBMS Specific Enterprise Physical Model"
E3. DataObject "Analytical Physical Model"
E4. DataObject "Datamart Physical Model"
E5. Artifact "Appl DB"
E6. SystemSoftware "ETL"
E7. Artifact "EDB/ODB"
E8. SystemSoftware "ETL"
E9. Artifact "EDW"
E10. SystemSoftware "ETL"
E11. Artifact "DM"
E12. SystemSoftware "ETL"
E13. Artifact "Interim store"
E14. SystemSoftware "ETL"
E15. SystemSoftware "ETL"
E16. Artifact "Interim store"
E17. SystemSoftware "ETL"
E18. Label "Creating lineage from source systems to analytical layer is a daunting task and very difficult to keep current"

Hubungan:
R1. Access dengan accessType=Read dari E12 ke E5
R2. Access dengan accessType=Write dari E12 ke E13
R3. Access dengan accessType=Read dari E14 ke E13
R4. Access dengan accessType=Write dari E14 ke E7
R5. Access dengan accessType=Read dari E10 ke E9
R6. Access dengan accessType=Write dari E10 ke E11
R7. Access dengan accessType=Read dari E8 ke E7
R8. Access dengan accessType=Write dari E8 ke E9
R9. Association dari E5 ke E1
R10. Association dari E7 ke E2
R11. Association dari E9 ke E3
R12. Association dari E11 ke E4
R13. Access dengan accessType=Write dari E15 ke E16
R14. Access dengan accessType=Read dari E15 ke E7
R15. Access dengan accessType=Read dari E17 ke E16
R16. Access dengan accessType=Write dari E17 ke E9
R17. Access dengan accessType=Write dari E6 ke E5
R18. Access dengan accessType=Write dari E6 ke E7
