Draw the following UML diagram in UML XMI. It has 16 elements and 5 relationships.
Title: Entity mapping

Elements:
E1. Class "EntityMapping"
E2. Operation "create" (inside E1)
E3. Operation "getIdentifierAttributeMapping" (inside E1)
E4. Operation "EntityMapping" (inside E1)
E5. Interface "DataSourceEntityMappingConfiguration"
E6. Operation "create" (inside E5)
E7. Class "AttributeMapping"
E8. Operation "create" (inside E7)
E9. Interface "DataSourceAttributeMappingConfiguration"
E10. Operation "create" (inside E9)
E11. Class "ValidationRule"
E12. Class "EntityMappingsRegistry"
E13. Operation "clearEntityMapping" (inside E12)
E14. Operation "getEntityMapping" (inside E12)
E15. Operation "registerEntityMapping" (inside E12)
E16. Class "DataSourcesRegistry"

Relationships:
R1. Association from E1 to E5 "entityMapping_dataSourceEntityConfiguration_1"
R2. Association from E7 to E9 "attributeMapping_dataSourceAttributeConfiguration_1"
R3. Association from E7 to E11 "attributeMapping_validationRule_1"
R4. Dependency from E1 to E16 "Obtain Datasource when create using"
R5. Dependency from E1 to E11 "generate validation rules of attributes using"
