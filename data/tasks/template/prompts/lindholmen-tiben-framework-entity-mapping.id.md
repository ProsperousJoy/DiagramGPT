Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 16 elemen dan 5 hubungan.
Judul: Entity mapping

Elemen:
E1. Class "EntityMapping"
E2. Operation "create" (di dalam E1)
E3. Operation "getIdentifierAttributeMapping" (di dalam E1)
E4. Operation "EntityMapping" (di dalam E1)
E5. Interface "DataSourceEntityMappingConfiguration"
E6. Operation "create" (di dalam E5)
E7. Class "AttributeMapping"
E8. Operation "create" (di dalam E7)
E9. Interface "DataSourceAttributeMappingConfiguration"
E10. Operation "create" (di dalam E9)
E11. Class "ValidationRule"
E12. Class "EntityMappingsRegistry"
E13. Operation "clearEntityMapping" (di dalam E12)
E14. Operation "getEntityMapping" (di dalam E12)
E15. Operation "registerEntityMapping" (di dalam E12)
E16. Class "DataSourcesRegistry"

Hubungan:
R1. Association dari E1 ke E5 "entityMapping_dataSourceEntityConfiguration_1"
R2. Association dari E7 ke E9 "attributeMapping_dataSourceAttributeConfiguration_1"
R3. Association dari E7 ke E11 "attributeMapping_validationRule_1"
R4. Dependency dari E1 ke E16 "Obtain Datasource when create using"
R5. Dependency dari E1 ke E11 "generate validation rules of attributes using"
