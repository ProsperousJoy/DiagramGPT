Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 17 elemen dan 13 hubungan.
Judul: MysqlDataSource - Update

Elemen:
E1. Interaction "MysqlDataSource Int. - Update"
E2. Lifeline "Actor" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E1)
E4. Lifeline ": MysqlDataSource" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E1)
E6. Lifeline "StatementFactory" (di dalam E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E1)
E8. Lifeline "update : UpdateStatement" (di dalam E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec2" (di dalam E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec4" (di dalam E1)
E11. BehaviorExecutionSpecification "BehaviorExecSpec6" (di dalam E1)
E12. Lifeline "SetStatement" (di dalam E1)
E13. BehaviorExecutionSpecification "BehaviorExecSpec3" (di dalam E1)
E14. Lifeline "WhereConditions" (di dalam E1)
E15. BehaviorExecutionSpecification "BehaviorExecSpec5" (di dalam E1)
E16. Lifeline "Driver" (di dalam E1)
E17. BehaviorExecutionSpecification "BehaviorExecSpec7" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E4 "update(entityMapping, entity)"
R2. Message dengan messageSort=synchCall dari E4 ke E6 "createUpdateStatementFromEntity(entityMapping, entity)"
R3. Message dengan messageSort=createMessage dari E6 ke E8 "instantiateUpdateStatement"
R4. Message dengan messageSort=synchCall dari E6 ke E8 "setTableName(entityMapping.dataSourceConfiguration.tableName)"
R5. Message dengan messageSort=synchCall dari E6 ke E12 "createKeyValueListFromEntity(entityMapping, entity)"
R6. Message dengan messageSort=reply dari E12 ke E6 "setStatement"
R7. Message dengan messageSort=synchCall dari E6 ke E8 "setSetStatement(setStatement)"
R8. Message dengan messageSort=synchCall dari E6 ke E14 "createEntityTargetFromEntity(entityMapping, entity)"
R9. Message dengan messageSort=reply dari E14 ke E6 "whereConditions"
R10. Message dengan messageSort=synchCall dari E6 ke E8 "setWhereDefinition(whereConditions)"
R11. Message dengan messageSort=synchCall dari E4 ke E16 "executeStatement(connexion, update)"
R12. Message dengan messageSort=reply dari E16 ke E4 "statementExecutionResult"
R13. Message dengan messageSort=reply dari E6 ke E4 "update"
