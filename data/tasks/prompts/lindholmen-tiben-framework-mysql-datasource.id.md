Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 72 elemen dan 38 hubungan.
Judul: Mysql datasource

Elemen:
E1. Class "MysqlDataSource"
E2. Interface "DataSource"
E3. Class "StatementFactory"
E4. Operation "createSelectStatementFromCriteriaSet" (di dalam E3)
E5. Operation "createUpdateStatementFromEntity" (di dalam E3)
E6. Operation "createInsertStatement" (di dalam E3)
E7. Operation "createDeleteStatement" (di dalam E3)
E8. Operation "createFromString" (di dalam E3)
E9. Class "SelectStatement"
E10. Interface "Statement"
E11. Operation "toString" (di dalam E10)
E12. Operation "isReadyToBeExecuted" (di dalam E10)
E13. Operation "getStatementParameters" (di dalam E10)
E14. Class "SelectExpr"
E15. Operation "createFromEntityAttributes" (di dalam E14)
E16. Operation "toString" (di dalam E14)
E17. Class "WhereConditions"
E18. Operation "createFromCriteriaSet" (di dalam E17)
E19. Operation "createEntityTargetFromEntity" (di dalam E17)
E20. Operation "toString" (di dalam E17)
E21. Operation "createFromExpr" (di dalam E17)
E22. Class "OrderByStatement"
E23. Operation "createFromOrderCriterias" (di dalam E22)
E24. Operation "toString" (di dalam E22)
E25. Class "LimitStatement"
E26. Operation "createFromLimitCriteria" (di dalam E25)
E27. Operation "toString" (di dalam E25)
E28. Class "Driver"
E29. Operation "executeStatement" (di dalam E28)
E30. Operation "connect" (di dalam E28)
E31. Operation "disconnect" (di dalam E28)
E32. Class "Connection"
E33. Class "StatementExecutionResult"
E34. Class "RowCollection"
E35. Class "RowToEntityConverter"
E36. Class "EntityCollection"
E37. Class "UpdateStatement"
E38. Class "SetStatement"
E39. Operation "createKeyValueListFromEntity" (di dalam E38)
E40. Operation "toString" (di dalam E38)
E41. Operation "getStatementParameters" (di dalam E38)
E42. Class "InsertStatement"
E43. Class "ColumnNamesListStatement"
E44. Operation "createFromEntityAttributes" (di dalam E43)
E45. Operation "toString" (di dalam E43)
E46. Class "ValuesStatement"
E47. Operation "createFromEntity" (di dalam E46)
E48. Operation "toString" (di dalam E46)
E49. Class "MysqlEntityAttributeMapper"
E50. Operation "setIdentifier" (di dalam E49)
E51. Operation "setAttributeValue" (di dalam E49)
E52. Operation "getColumnName" (di dalam E49)
E53. Operation "getColumnValue" (di dalam E49)
E54. Operation "getIdentifierValue" (di dalam E49)
E55. Operation "getIdentifierAttributeName" (di dalam E49)
E56. Class "DeleteStatement"
E57. Class "Row"
E58. Class "GenericStatement"
E59. Operation "setStatementParameters" (di dalam E58)
E60. Operation "GenericStatement" (di dalam E58)
E61. Class "ProxyAbleGenericCollection"
E62. Interface "Converter"
E63. Class "AssociativeArray"
E64. Class "GenericCollection"
E65. Class "Expr"
E66. Operation "concat" (di dalam E65)
E67. Operation "fromString" (di dalam E65)
E68. Operation "toString" (di dalam E65)
E69. Operation "Expr" (di dalam E65)
E70. Class "DataSourceTypeConvertersRegistry"
E71. Class "MatchCriteria"
E72. Class "OrderCriteria"

Hubungan:
R1. InterfaceRealization dari E1 ke E2 "InterfaceRealization1"
R2. InterfaceRealization dari E9 ke E10 "InterfaceRealization1"
R3. Dependency dari E28 ke E33 "store statement result into"
R4. Association dari E33 ke E34 "statementExecutionResult_resultCollection_1"
R5. Dependency dari E1 ke E3 "map crud operations by create statements with"
R6. Dependency dari E3 ke E9 "create select from criteria set"
R7. Dependency dari E3 ke E17 "handle WhereConditions using"
R8. Dependency dari E3 ke E25 "handle LimitStatements using"
R9. Dependency dari E3 ke E14 "handle SelectExpr using"
R10. Dependency dari E3 ke E22 "handle OrderByStatement using"
R11. Dependency dari E1 ke E28 "communicate with mysql using"
R12. Dependency dari E1 ke E36 "convert select statement result to"
R13. Dependency dari E28 ke E32 "instantiate and store connexion to mysql into"
R14. Dependency dari E3 ke E37 "create update from entity"
R15. InterfaceRealization dari E37 ke E10 "InterfaceRealization1"
R16. Dependency dari E3 ke E38 "Handle set statement using"
R17. Dependency dari E3 ke E42 "create insert from entity"
R18. Dependency dari E3 ke E43 "handle insert statement columns list using"
R19. Dependency dari E3 ke E46 "handle insert values statement using"
R20. Dependency dari E3 ke E56 "create delete from entity"
R21. InterfaceRealization dari E42 ke E10 "InterfaceRealization1"
R22. InterfaceRealization dari E56 ke E10 "InterfaceRealization1"
R23. Dependency dari E3 ke E58 "create generic statement from string"
R24. InterfaceRealization dari E58 ke E10 "InterfaceRealization1"
R25. Dependency dari E1 ke E35 "telling how to convert resultcollection in entityCollection using"
R26. Generalization dari E34 ke E61
R27. InterfaceRealization dari E35 ke E62 "InterfaceRealization1"
R28. Dependency dari E35 ke E49 "handle attribute mapping using"
R29. Generalization dari E57 ke E63
R30. Generalization dari E43 ke E64
R31. Generalization dari E46 ke E63
R32. Generalization dari E14 ke E64
R33. Generalization dari E22 ke E63
R34. Generalization dari E38 ke E63
R35. Dependency dari E49 ke E70 "find data converters using"
R36. Dependency dari E17 ke E71 "Express Entity Targeting using"
R37. Dependency dari E17 ke E64 "Store data into"
R38. Dependency dari E22 ke E72 "Create From"
