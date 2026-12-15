Draw the following UML diagram in UML XMI. It has 17 elements and 13 relationships.
Title: MysqlDataSource - Update

Elements:
E1. Interaction "MysqlDataSource Int. - Update"
E2. Lifeline "Actor" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E1)
E4. Lifeline ": MysqlDataSource" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E1)
E6. Lifeline "StatementFactory" (inside E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E1)
E8. Lifeline "update : UpdateStatement" (inside E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec2" (inside E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec4" (inside E1)
E11. BehaviorExecutionSpecification "BehaviorExecSpec6" (inside E1)
E12. Lifeline "SetStatement" (inside E1)
E13. BehaviorExecutionSpecification "BehaviorExecSpec3" (inside E1)
E14. Lifeline "WhereConditions" (inside E1)
E15. BehaviorExecutionSpecification "BehaviorExecSpec5" (inside E1)
E16. Lifeline "Driver" (inside E1)
E17. BehaviorExecutionSpecification "BehaviorExecSpec7" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E2 to E4 "update(entityMapping, entity)"
R2. Message with messageSort=synchCall from E4 to E6 "createUpdateStatementFromEntity(entityMapping, entity)"
R3. Message with messageSort=createMessage from E6 to E8 "instantiateUpdateStatement"
R4. Message with messageSort=synchCall from E6 to E8 "setTableName(entityMapping.dataSourceConfiguration.tableName)"
R5. Message with messageSort=synchCall from E6 to E12 "createKeyValueListFromEntity(entityMapping, entity)"
R6. Message with messageSort=reply from E12 to E6 "setStatement"
R7. Message with messageSort=synchCall from E6 to E8 "setSetStatement(setStatement)"
R8. Message with messageSort=synchCall from E6 to E14 "createEntityTargetFromEntity(entityMapping, entity)"
R9. Message with messageSort=reply from E14 to E6 "whereConditions"
R10. Message with messageSort=synchCall from E6 to E8 "setWhereDefinition(whereConditions)"
R11. Message with messageSort=synchCall from E4 to E16 "executeStatement(connexion, update)"
R12. Message with messageSort=reply from E16 to E4 "statementExecutionResult"
R13. Message with messageSort=reply from E6 to E4 "update"
