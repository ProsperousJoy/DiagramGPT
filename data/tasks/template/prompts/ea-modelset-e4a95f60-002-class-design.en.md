Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 24 elements and 13 relationships.
Title: 002 Class Design

Elements:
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

Relationships:
R1. Serving from E10 to E9
R2. Triggering from E10 to E11
R3. Composition from E24 to E23
R4. Realization from E11 to E13
R5. Serving from E14 to E11
R6. Realization from E14 to E13
R7. Composition from E14 to E19
R8. Realization from E21 to E18
R9. Realization from E19 to E21
R10. Realization from E22 to E21
R11. Access with accessType=Write from E22 to E24
R12. Access with accessType=Write from E22 to E23
R13. Serving from E22 to E19
