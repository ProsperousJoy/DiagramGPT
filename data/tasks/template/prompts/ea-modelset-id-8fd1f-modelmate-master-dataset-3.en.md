Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 35 elements and 33 relationships.
Title: ModelMate Master Dataset 3

Elements:
E1. DataObject "AllowedRelationsArchiMate30VBA-public.xlsm (Gerben Wierda)"
E2. Artifact "ArchiMate Specification"
E3. DataObject "log.txt"
E4. DataObject ""MA Core Set" Relationship Matrix" (inside E1)
E5. Artifact "Archi Project relationships.xml"
E6. DataObject "CoreSet.prolog"
E7. DataObject "outfile.prolog"
E8. ApplicationComponent "CreatePrologList() VBA Macro" (inside E1)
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
E26. DataObject "Derived" (inside E20)
E27. Artifact "ArchiMate Knowledge & Experience"
E28. DataObject "Parallelspace_ModelMate_MasterDataset_CompleteNN.csv"
E29. DataObject "Parallelspace_ModelMate_MasterDataset_CompleteNN.accdb MS Access DB"
E30. DataObject "Complete" (inside E20)
E31. Artifact "Mastering ArchiMate PDF (Gerben Wierda)"
E32. DataObject "Elements" (inside E20)
E33. ApplicationComponent "Neo4j Community Edition 3.0.6"
E34. DataObject "Parallelspace_ModelMate_MasterDataset_CompleteNN.cql (Michael Herman)"
E35. DataObject "Relations" (inside E20)

Relationships:
R1. Serving from E2 to E16
R2. Serving from E5 to E16
R3. Serving from E19 to E16
R4. Assignment from E24 to E16
R5. Assignment from E24 to E17
R6. Realization from E16 to E22
R7. Association from E16 to E1
R8. Flow from E16 to E17
R9. Serving from E27 to E16
R10. Access with accessType=Write from E10 to E6
R11. Access with accessType=Write from E10 to E7
R12. Access with accessType=Write from E10 to E11
R13. Access with accessType=Write from E10 to E3
R14. Association from E10 to E17
R15. Access with accessType=Write from E8 to E4
R16. Aggregation from E4 to E6
R17. Association from E11 to E12
R18. Association from E11 to E26
R19. Realization from E17 to E23
R20. Flow from E17 to E18
R21. Access with accessType=Write from E13 to E12
R22. Access with accessType=Write from E13 to E14
R23. Association from E30 to E28
R24. Association from E28 to E29
R25. Access with accessType=Write from E33 to E28
R26. Access with accessType=Write from E33 to E34
R27. Association from E18 to E13
R28. Association from E18 to E20
R29. Association from E18 to E28
R30. Association from E18 to E29
R31. Association from E18 to E34
R32. Serving from E31 to E16
R33. Assignment from E21 to E18
