Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 13 elemen dan 9 hubungan.
Judul: MysqlDataSource - Delete

Elemen:
E1. Interaction "MysqlDataSource Int. - Delete"
E2. Lifeline "Actor" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E1)
E4. Lifeline ": MysqlDataSource" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E1)
E6. Lifeline "StatementFactory" (di dalam E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E1)
E8. Lifeline "delete : DeleteStatement" (di dalam E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec2" (di dalam E1)
E10. Lifeline "WhereConditions" (di dalam E1)
E11. BehaviorExecutionSpecification "BehaviorExecSpec3" (di dalam E1)
E12. Lifeline "Driver" (di dalam E1)
E13. BehaviorExecutionSpecification "BehaviorExecSpec4" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E4 "delete(entityMapping, entity)"
R2. Message dengan messageSort=synchCall dari E4 ke E6 "createDeleteStatement(entityMapping, entity)"
R3. Message dengan messageSort=createMessage dari E6 ke E8 "instantiateDeleteStatement"
R4. Message dengan messageSort=synchCall dari E6 ke E8 "setTableName(entityMapping.dataSourceConfiguration.tableName)"
R5. Message dengan messageSort=synchCall dari E6 ke E10 "createEntityTargetFromEntity(entityMapping, entity)"
R6. Message dengan messageSort=reply dari E10 ke E6 "whereConditions"
R7. Message dengan messageSort=reply dari E6 ke E4 "delete"
R8. Message dengan messageSort=synchCall dari E4 ke E12 "executeStatement(connexion, delete)"
R9. Message dengan messageSort=reply dari E12 ke E4 "statementExecutionResult"
