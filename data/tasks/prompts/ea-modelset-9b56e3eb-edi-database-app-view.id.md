Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 26 hubungan.
Judul: EDI Database App View

Elemen:
E1. BusinessActor "HBX Staff"
E2. BusinessService "Benefit Enrollment Admin"
E3. ApplicationProcess "Enrollment Chain of Responsibility"
E4. ApplicationService "Enrollment EDI Data Management"
E5. DataObject "Benefit Enrollment Transaction"
E6. ApplicationProcess "Reducer" (di dalam E3)
E7. ApplicationProcess "Enricher" (di dalam E3)
E8. ApplicationProcess "Persister" (di dalam E3)
E9. ApplicationProcess "Publisher" (di dalam E3)
E10. ApplicationService "EDI Transform Service"
E11. DataObject "Member Enrollment Data"
E12. DataObject "SHOP Group Data"
E13. DataObject "Transaction Journal Data"
E14. ApplicationComponent "EDI CODEC"
E15. Artifact "Event CV Doc"
E16. Artifact "Member Database Collections"
E17. Artifact "Benefit Enrollment Database Collections"
E18. Artifact "Carrier and Benefit Product Collections"
E19. Artifact "Employer Database Collections"
E20. Artifact "EDI Transactions Database Collections"
E21. Artifact "ASC X12 834 XML"
E22. TechnologyService "Database Management"
E23. SystemSoftware "MongoDB"

Hubungan:
R1. Realization dari E14 ke E10
R2. Realization dari E15 ke E5
R3. Access dengan accessType=Write dari E22 ke E16
R4. Access dengan accessType=Write dari E22 ke E17
R5. Access dengan accessType=Write dari E22 ke E19
R6. Access dengan accessType=Write dari E22 ke E20
R7. Realization dari E23 ke E22
R8. Realization dari E16 ke E11
R9. Realization dari E19 ke E12
R10. Realization dari E20 ke E13
R11. Realization dari E17 ke E11
R12. Access dengan accessType=Write dari E3 ke E11
R13. Access dengan accessType=Write dari E3 ke E12
R14. Access dengan accessType=Write dari E3 ke E13
R15. Flow dari E6 ke E7
R16. Access dengan accessType=Write dari E6 ke E5
R17. Flow dari E7 ke E8
R18. Flow dari E8 ke E9
R19. Serving dari E2 ke E1
R20. Access dengan accessType=Write dari E4 ke E11
R21. Serving dari E4 ke E2
R22. Access dengan accessType=Write dari E4 ke E12
R23. Access dengan accessType=Write dari E4 ke E13
R24. Serving dari E10 ke E9
R25. Realization dari E18 ke E11
R26. Realization dari E21 ke E14
