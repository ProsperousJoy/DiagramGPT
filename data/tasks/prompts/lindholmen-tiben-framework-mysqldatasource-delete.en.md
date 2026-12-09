Draw the following UML diagram in UML XMI. It has 13 elements and 9 relationships.
Title: MysqlDataSource - Delete

Elements:
E1. Interaction "MysqlDataSource Int. - Delete"
E2. Lifeline "Actor" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E1)
E4. Lifeline ": MysqlDataSource" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E1)
E6. Lifeline "StatementFactory" (inside E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E1)
E8. Lifeline "delete : DeleteStatement" (inside E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec2" (inside E1)
E10. Lifeline "WhereConditions" (inside E1)
E11. BehaviorExecutionSpecification "BehaviorExecSpec3" (inside E1)
E12. Lifeline "Driver" (inside E1)
E13. BehaviorExecutionSpecification "BehaviorExecSpec4" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E2 to E4 "delete(entityMapping, entity)"
R2. Message with messageSort=synchCall from E4 to E6 "createDeleteStatement(entityMapping, entity)"
R3. Message with messageSort=createMessage from E6 to E8 "instantiateDeleteStatement"
R4. Message with messageSort=synchCall from E6 to E8 "setTableName(entityMapping.dataSourceConfiguration.tableName)"
R5. Message with messageSort=synchCall from E6 to E10 "createEntityTargetFromEntity(entityMapping, entity)"
R6. Message with messageSort=reply from E10 to E6 "whereConditions"
R7. Message with messageSort=reply from E6 to E4 "delete"
R8. Message with messageSort=synchCall from E4 to E12 "executeStatement(connexion, delete)"
R9. Message with messageSort=reply from E12 to E4 "statementExecutionResult"
