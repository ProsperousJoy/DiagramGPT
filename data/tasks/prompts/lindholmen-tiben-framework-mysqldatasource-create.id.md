Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 19 elemen dan 14 hubungan.
Judul: MysqlDataSource - Create

Elemen:
E1. Interaction "MysqlDataSource Int. - Create"
E2. Lifeline "Actor" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E1)
E4. Lifeline ": MysqlDataSource" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E1)
E6. Lifeline "StatementFactory" (di dalam E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E1)
E8. Lifeline "insert : InsertStatement" (di dalam E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec2" (di dalam E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec4" (di dalam E1)
E11. BehaviorExecutionSpecification "BehaviorExecSpec6" (di dalam E1)
E12. Lifeline "ColumnNamesListStatement" (di dalam E1)
E13. BehaviorExecutionSpecification "BehaviorExecSpec3" (di dalam E1)
E14. Lifeline "ValuesStatement" (di dalam E1)
E15. BehaviorExecutionSpecification "BehaviorExecSpec5" (di dalam E1)
E16. Lifeline "Driver" (di dalam E1)
E17. BehaviorExecutionSpecification "BehaviorExecSpec7" (di dalam E1)
E18. Lifeline "EntityAttributeMapper" (di dalam E1)
E19. BehaviorExecutionSpecification "BehaviorExecSpec8" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E4 "create(entityMapping, entity)"
R2. Message dengan messageSort=synchCall dari E4 ke E6 "createInsertStatement(entityMapping, entity)"
R3. Message dengan messageSort=createMessage dari E6 ke E8 "instantiateInsertStatement"
R4. Message dengan messageSort=synchCall dari E6 ke E8 "setTableName(entityMapping.dataSourceConfiguration.tableName)"
R5. Message dengan messageSort=synchCall dari E6 ke E12 "createFromEntityAttributes(entityMapping.attributes)"
R6. Message dengan messageSort=reply dari E12 ke E6 "columnNamesListStatement"
R7. Message dengan messageSort=synchCall dari E6 ke E8 "setColumnNamesListStatement(columnNamesListStatement)"
R8. Message dengan messageSort=synchCall dari E6 ke E14 "createFromEntity(entityMapping, entity)"
R9. Message dengan messageSort=reply dari E14 ke E6 "valuesStatement"
R10. Message dengan messageSort=synchCall dari E6 ke E8 "setValuesStatement(valuesStatement)"
R11. Message dengan messageSort=reply dari E6 ke E4 "insert"
R12. Message dengan messageSort=synchCall dari E4 ke E16 "executeStatement(connection, insert)"
R13. Message dengan messageSort=reply dari E16 ke E4 "statementExecutionResult"
R14. Message dengan messageSort=synchCall dari E4 ke E18 "setIdentifier(entityMapping, entity, statementExecutionResult.lastInsertId)"
