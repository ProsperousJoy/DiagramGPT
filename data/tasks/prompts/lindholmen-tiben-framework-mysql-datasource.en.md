Draw the following UML diagram in UML XMI. It has 72 elements and 38 relationships.
Title: Mysql datasource

Elements:
E1. Class "MysqlDataSource"
E2. Interface "DataSource"
E3. Class "StatementFactory"
E4. Operation "createSelectStatementFromCriteriaSet" (inside E3)
E5. Operation "createUpdateStatementFromEntity" (inside E3)
E6. Operation "createInsertStatement" (inside E3)
E7. Operation "createDeleteStatement" (inside E3)
E8. Operation "createFromString" (inside E3)
E9. Class "SelectStatement"
E10. Interface "Statement"
E11. Operation "toString" (inside E10)
E12. Operation "isReadyToBeExecuted" (inside E10)
E13. Operation "getStatementParameters" (inside E10)
E14. Class "SelectExpr"
E15. Operation "createFromEntityAttributes" (inside E14)
E16. Operation "toString" (inside E14)
E17. Class "WhereConditions"
E18. Operation "createFromCriteriaSet" (inside E17)
E19. Operation "createEntityTargetFromEntity" (inside E17)
E20. Operation "toString" (inside E17)
E21. Operation "createFromExpr" (inside E17)
E22. Class "OrderByStatement"
E23. Operation "createFromOrderCriterias" (inside E22)
E24. Operation "toString" (inside E22)
E25. Class "LimitStatement"
E26. Operation "createFromLimitCriteria" (inside E25)
E27. Operation "toString" (inside E25)
E28. Class "Driver"
E29. Operation "executeStatement" (inside E28)
E30. Operation "connect" (inside E28)
E31. Operation "disconnect" (inside E28)
E32. Class "Connection"
E33. Class "StatementExecutionResult"
E34. Class "RowCollection"
E35. Class "RowToEntityConverter"
E36. Class "EntityCollection"
E37. Class "UpdateStatement"
E38. Class "SetStatement"
E39. Operation "createKeyValueListFromEntity" (inside E38)
E40. Operation "toString" (inside E38)
E41. Operation "getStatementParameters" (inside E38)
E42. Class "InsertStatement"
E43. Class "ColumnNamesListStatement"
E44. Operation "createFromEntityAttributes" (inside E43)
E45. Operation "toString" (inside E43)
E46. Class "ValuesStatement"
E47. Operation "createFromEntity" (inside E46)
E48. Operation "toString" (inside E46)
E49. Class "MysqlEntityAttributeMapper"
E50. Operation "setIdentifier" (inside E49)
E51. Operation "setAttributeValue" (inside E49)
E52. Operation "getColumnName" (inside E49)
E53. Operation "getColumnValue" (inside E49)
E54. Operation "getIdentifierValue" (inside E49)
E55. Operation "getIdentifierAttributeName" (inside E49)
E56. Class "DeleteStatement"
E57. Class "Row"
E58. Class "GenericStatement"
E59. Operation "setStatementParameters" (inside E58)
E60. Operation "GenericStatement" (inside E58)
E61. Class "ProxyAbleGenericCollection"
E62. Interface "Converter"
E63. Class "AssociativeArray"
E64. Class "GenericCollection"
E65. Class "Expr"
E66. Operation "concat" (inside E65)
E67. Operation "fromString" (inside E65)
E68. Operation "toString" (inside E65)
E69. Operation "Expr" (inside E65)
E70. Class "DataSourceTypeConvertersRegistry"
E71. Class "MatchCriteria"
E72. Class "OrderCriteria"

Relationships:
R1. InterfaceRealization from E1 to E2 "InterfaceRealization1"
R2. InterfaceRealization from E9 to E10 "InterfaceRealization1"
R3. Dependency from E28 to E33 "store statement result into"
R4. Association from E33 to E34 "statementExecutionResult_resultCollection_1"
R5. Dependency from E1 to E3 "map crud operations by create statements with"
R6. Dependency from E3 to E9 "create select from criteria set"
R7. Dependency from E3 to E17 "handle WhereConditions using"
R8. Dependency from E3 to E25 "handle LimitStatements using"
R9. Dependency from E3 to E14 "handle SelectExpr using"
R10. Dependency from E3 to E22 "handle OrderByStatement using"
R11. Dependency from E1 to E28 "communicate with mysql using"
R12. Dependency from E1 to E36 "convert select statement result to"
R13. Dependency from E28 to E32 "instantiate and store connexion to mysql into"
R14. Dependency from E3 to E37 "create update from entity"
R15. InterfaceRealization from E37 to E10 "InterfaceRealization1"
R16. Dependency from E3 to E38 "Handle set statement using"
R17. Dependency from E3 to E42 "create insert from entity"
R18. Dependency from E3 to E43 "handle insert statement columns list using"
R19. Dependency from E3 to E46 "handle insert values statement using"
R20. Dependency from E3 to E56 "create delete from entity"
R21. InterfaceRealization from E42 to E10 "InterfaceRealization1"
R22. InterfaceRealization from E56 to E10 "InterfaceRealization1"
R23. Dependency from E3 to E58 "create generic statement from string"
R24. InterfaceRealization from E58 to E10 "InterfaceRealization1"
R25. Dependency from E1 to E35 "telling how to convert resultcollection in entityCollection using"
R26. Generalization from E34 to E61
R27. InterfaceRealization from E35 to E62 "InterfaceRealization1"
R28. Dependency from E35 to E49 "handle attribute mapping using"
R29. Generalization from E57 to E63
R30. Generalization from E43 to E64
R31. Generalization from E46 to E63
R32. Generalization from E14 to E64
R33. Generalization from E22 to E63
R34. Generalization from E38 to E63
R35. Dependency from E49 to E70 "find data converters using"
R36. Dependency from E17 to E71 "Express Entity Targeting using"
R37. Dependency from E17 to E64 "Store data into"
R38. Dependency from E22 to E72 "Create From"
