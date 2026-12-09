Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 21 elemen dan 7 hubungan.
Judul: Entity repository

Elemen:
E1. Class "EntityRepository"
E2. Operation "find" (di dalam E1)
E3. Operation "persist" (di dalam E1)
E4. Operation "delete" (di dalam E1)
E5. Operation "instantiateFromEntityClassName" (di dalam E1)
E6. Class "DataSourcesRegistry"
E7. Operation "getDataSource" (di dalam E6)
E8. Operation "registerDataSource" (di dalam E6)
E9. Interface "DataSource"
E10. Operation "read" (di dalam E9)
E11. Operation "update" (di dalam E9)
E12. Operation "create" (di dalam E9)
E13. Operation "delete" (di dalam E9)
E14. Operation "getEntityMappingConfigurationClassName" (di dalam E9)
E15. Operation "getAttributeMappingConfigurationClassName" (di dalam E9)
E16. Class "EntityCollection"
E17. Interface "Entity"
E18. Class "EntityMapping"
E19. Class "CriteriaSet"
E20. Class "ProxyAbleGenericCollection"
E21. Class "EntityMappingsRegistry"

Hubungan:
R1. Dependency dari E1 ke E6 "connect to source using"
R2. Dependency dari E9 ke E16 "generate from datasource"
R3. Dependency dari E9 ke E18 "map data source to entities using"
R4. Dependency dari E1 ke E19 "retrieve entities from dataSource using"
R5. Generalization dari E16 ke E20
R6. Dependency dari E1 ke E17 "handle from datasource"
R7. Dependency dari E1 ke E21 "Retrieve entitymapping using"
