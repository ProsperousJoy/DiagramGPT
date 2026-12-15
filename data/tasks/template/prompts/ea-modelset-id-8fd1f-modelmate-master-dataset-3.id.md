Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 35 elemen dan 33 hubungan.
Judul: ModelMate Master Dataset 3

Elemen:
E1. DataObject "AllowedRelationsArchiMate30VBA-public.xlsm (Gerben Wierda)"
E2. Artifact "ArchiMate Specification"
E3. DataObject "log.txt"
E4. DataObject ""MA Core Set" Relationship Matrix" (di dalam E1)
E5. Artifact "Archi Project relationships.xml"
E6. DataObject "CoreSet.prolog"
E7. DataObject "outfile.prolog"
E8. ApplicationComponent "CreatePrologList() VBA Macro" (di dalam E1)
E9. Artifact "Archi Project Issue #164 Errata"
E10. ApplicationComponent "Derivation.py Script (Gerben Wierda)"
E11. DataObject "outfile.csv"
E12. DataObject "outfile.xml"
E13. ApplicationComponent "relationships.xml XSL Transform (Ed Roberts)"
E14. DataObject "Archi relationships.xml"
E15. Artifact "Individual Contributors' Data"
E16. BusinessProcess "1. ArchiMate 3.0 Master Dataset Resolution Process"
E17. BusinessProcess "2. Derived Relations Analysis & Generation Process"
E18. BusinessProcess "3. Downstream Master Dataset Formatting Processes"
E19. Artifact "Vendor Implementations"
E20. DataObject "Parallelspace_ModelMate_MasterDataset_CoreAndDerivedNN.xlsx (Michael Herman)"
E21. BusinessActor "Michael Herman (Parallelspace), Ed Roberts (Elparazim)"
E22. Goal "Based on the Specification, what is the best practices Core Relations relationship matrix (and gaps)?"
E23. Goal "Based on the Specification, what is best practices Derviation Rule algorithm (and gaps)?"
E24. BusinessActor "Gerben Wierda, Mastering ArchiMate"
E25. Artifact "Linkedin ArchiMate Group Errata Postings"
E26. DataObject "Derived" (di dalam E20)
E27. Artifact "ArchiMate Knowledge & Experience"
E28. DataObject "Parallelspace_ModelMate_MasterDataset_CompleteNN.csv"
E29. DataObject "Parallelspace_ModelMate_MasterDataset_CompleteNN.accdb MS Access DB"
E30. DataObject "Complete" (di dalam E20)
E31. Artifact "Mastering ArchiMate PDF (Gerben Wierda)"
E32. DataObject "Elements" (di dalam E20)
E33. ApplicationComponent "Neo4j Community Edition 3.0.6"
E34. DataObject "Parallelspace_ModelMate_MasterDataset_CompleteNN.cql (Michael Herman)"
E35. DataObject "Relations" (di dalam E20)

Hubungan:
R1. Serving dari E2 ke E16
R2. Serving dari E5 ke E16
R3. Serving dari E19 ke E16
R4. Assignment dari E24 ke E16
R5. Assignment dari E24 ke E17
R6. Realization dari E16 ke E22
R7. Association dari E16 ke E1
R8. Flow dari E16 ke E17
R9. Serving dari E27 ke E16
R10. Access dengan accessType=Write dari E10 ke E6
R11. Access dengan accessType=Write dari E10 ke E7
R12. Access dengan accessType=Write dari E10 ke E11
R13. Access dengan accessType=Write dari E10 ke E3
R14. Association dari E10 ke E17
R15. Access dengan accessType=Write dari E8 ke E4
R16. Aggregation dari E4 ke E6
R17. Association dari E11 ke E12
R18. Association dari E11 ke E26
R19. Realization dari E17 ke E23
R20. Flow dari E17 ke E18
R21. Access dengan accessType=Write dari E13 ke E12
R22. Access dengan accessType=Write dari E13 ke E14
R23. Association dari E30 ke E28
R24. Association dari E28 ke E29
R25. Access dengan accessType=Write dari E33 ke E28
R26. Access dengan accessType=Write dari E33 ke E34
R27. Association dari E18 ke E13
R28. Association dari E18 ke E20
R29. Association dari E18 ke E28
R30. Association dari E18 ke E29
R31. Association dari E18 ke E34
R32. Serving dari E31 ke E16
R33. Assignment dari E21 ke E18
