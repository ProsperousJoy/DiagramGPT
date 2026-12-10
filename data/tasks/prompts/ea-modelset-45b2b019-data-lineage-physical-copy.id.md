Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 25 hubungan.
Judul: Data lineage physical (copy)

Elemen:
E1. BusinessObject "Conceptual Model"
E2. SystemSoftware "System Software"
E3. SystemSoftware "System Software"
E4. TechnologyCollaboration "Technology Collaboration"
E5. DataObject "Enterprise Logical Model"
E6. DataObject "Analytical Logical Model"
E7. DataObject "Application Logical Model"
E8. DataObject "Analytical Physical Model"
E9. DataObject "Application Physical Model"
E10. DataObject "DBMS Specific Enterprise Physical Model"
E11. DataObject "Datamart Physical Model"
E12. TechnologyProcess "integration technology"
E13. Artifact "Appl DB"
E14. SystemSoftware "ETL"
E15. Artifact "EDB/ODB"
E16. SystemSoftware "ETL"
E17. Artifact "EDW"
E18. SystemSoftware "ETL"
E19. Artifact "DM"
E20. SystemSoftware "ETL"
E21. Artifact "Interim store"
E22. SystemSoftware "ETL"
E23. SystemSoftware "ETL"
E24. Artifact "Interim store"
E25. SystemSoftware "ETL"
E26. Label "Creating lineage from source systems to analytical layer is a daunting task and very difficult to keep current. tooling"

Hubungan:
R1. Association dari E10 ke E5 "derived lineage"
R2. Association dari E9 ke E5 "lineage"
R3. Association dari E8 ke E6 "Transformed into"
R4. Access dengan accessType=Read dari E20 ke E13
R5. Access dengan accessType=Write dari E20 ke E21
R6. Access dengan accessType=Read dari E22 ke E21
R7. Access dengan accessType=Write dari E22 ke E15
R8. Access dengan accessType=Read dari E18 ke E17
R9. Access dengan accessType=Write dari E18 ke E19
R10. Access dengan accessType=Read dari E16 ke E15
R11. Access dengan accessType=Write dari E16 ke E17
R12. Association dari E13 ke E9
R13. Association dari E15 ke E10
R14. Association dari E17 ke E8
R15. Association dari E19 ke E11
R16. Access dengan accessType=Write dari E23 ke E24
R17. Access dengan accessType=Read dari E23 ke E15
R18. Access dengan accessType=Read dari E25 ke E24
R19. Access dengan accessType=Write dari E25 ke E17
R20. Access dengan accessType=Write dari E14 ke E13
R21. Access dengan accessType=Write dari E14 ke E15
R22. Realization dari E7 ke E1 "derive"
R23. Association dari E7 ke E5 "lineage"
R24. Realization dari E5 ke E1 "Transformed from"
R25. Association dari E5 ke E6 "lineage"
