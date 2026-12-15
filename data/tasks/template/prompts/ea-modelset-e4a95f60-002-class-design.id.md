Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 24 elemen dan 13 hubungan.
Judul: 002 Class Design

Elemen:
E1. Label "Application Classes"
E2. Label "Client API Classes"
E3. Label "DBMS Server API Classes"
E4. Label "DBMS Server Proxy Classes - 'Client API' is viewed as 'external' and thus requires protection - Functional logic in public methods here"
E5. Label "DBMS Server Implementation Classes - Member variables here - Private methods here - Low level implementation choices here"
E6. Label "User application only has knowledge of these classes"
E7. Label "Server side extensions only have knowledge of these classes"
E8. Label "Server side implementations hidden in these classes"
E9. ApplicationComponent "Your Application Here"
E10. ApplicationComponent "GroundUpDB <Factory>"
E11. ApplicationComponent "EmbeddedDatabase <pImpl>"
E12. Label "This allows for a 'Remote Cluster Database' variant to be created in future."
E13. ApplicationComponent "IDatabase <Interface>"
E14. ApplicationComponent "EmbeddedDatabase::Impl <Facade>"
E15. Label "Other stores will be part of the Embedded Database Impl in future - E.g. Document, Columnar, Graph/Triple, search index and so on"
E16. Label "User Stories [Software developer using GroundUpDB]:- [Who] As a software developer using GroundUpDB [What] I'd like to #include files as I do with other projects [Value] To make learning how to use GroundUpDB in C++ easier [Who] As a software developer using GroundUpDB [What] I need to scope my imports to namespaces [Value] In order to avoid collisions in class and type names [Who] As a software developer using GroundUpDB [What] I want to use an updated DB library without recompiling [Value] To minimise disruption to my application's users"
E17. Label "User Story [GroundUpDB Product Owner]:- [Who] As the GroundUpDB product owner [What] I want to be able to accept new component implementations without reworking my code [Value] To minimise the cost of integrating new contributions, and make adding contributions easy"
E18. ApplicationComponent "IDatabaseStore <Interface>"
E19. ApplicationComponent "DefaultKeyValueStore <pImpl>"
E20. Label "Default implementation is file system based for now"
E21. ApplicationComponent "IKeyValueStore <Interface>"
E22. ApplicationComponent "DefaultKeyValueStore::Impl <Std>"
E23. DataObject "Key-Value Pair"
E24. DataObject "File System"

Hubungan:
R1. Serving dari E10 ke E9
R2. Triggering dari E10 ke E11
R3. Composition dari E24 ke E23
R4. Realization dari E11 ke E13
R5. Serving dari E14 ke E11
R6. Realization dari E14 ke E13
R7. Composition dari E14 ke E19
R8. Realization dari E21 ke E18
R9. Realization dari E19 ke E21
R10. Realization dari E22 ke E21
R11. Access dengan accessType=Write dari E22 ke E24
R12. Access dengan accessType=Write dari E22 ke E23
R13. Serving dari E22 ke E19
