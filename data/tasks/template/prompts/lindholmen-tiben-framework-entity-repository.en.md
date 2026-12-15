Draw the following UML diagram in UML XMI. It has 21 elements and 7 relationships.
Title: Entity repository

Elements:
E1. Class "EntityRepository"
E2. Operation "find" (inside E1)
E3. Operation "persist" (inside E1)
E4. Operation "delete" (inside E1)
E5. Operation "instantiateFromEntityClassName" (inside E1)
E6. Class "DataSourcesRegistry"
E7. Operation "getDataSource" (inside E6)
E8. Operation "registerDataSource" (inside E6)
E9. Interface "DataSource"
E10. Operation "read" (inside E9)
E11. Operation "update" (inside E9)
E12. Operation "create" (inside E9)
E13. Operation "delete" (inside E9)
E14. Operation "getEntityMappingConfigurationClassName" (inside E9)
E15. Operation "getAttributeMappingConfigurationClassName" (inside E9)
E16. Class "EntityCollection"
E17. Interface "Entity"
E18. Class "EntityMapping"
E19. Class "CriteriaSet"
E20. Class "ProxyAbleGenericCollection"
E21. Class "EntityMappingsRegistry"

Relationships:
R1. Dependency from E1 to E6 "connect to source using"
R2. Dependency from E9 to E16 "generate from datasource"
R3. Dependency from E9 to E18 "map data source to entities using"
R4. Dependency from E1 to E19 "retrieve entities from dataSource using"
R5. Generalization from E16 to E20
R6. Dependency from E1 to E17 "handle from datasource"
R7. Dependency from E1 to E21 "Retrieve entitymapping using"
