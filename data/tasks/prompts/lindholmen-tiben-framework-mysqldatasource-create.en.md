Draw the following UML diagram in UML XMI. It has 19 elements and 14 relationships.
Title: MysqlDataSource - Create

Elements:
E1. Interaction "MysqlDataSource Int. - Create"
E2. Lifeline "Actor" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E1)
E4. Lifeline ": MysqlDataSource" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E1)
E6. Lifeline "StatementFactory" (inside E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E1)
E8. Lifeline "insert : InsertStatement" (inside E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec2" (inside E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec4" (inside E1)
E11. BehaviorExecutionSpecification "BehaviorExecSpec6" (inside E1)
E12. Lifeline "ColumnNamesListStatement" (inside E1)
E13. BehaviorExecutionSpecification "BehaviorExecSpec3" (inside E1)
E14. Lifeline "ValuesStatement" (inside E1)
E15. BehaviorExecutionSpecification "BehaviorExecSpec5" (inside E1)
E16. Lifeline "Driver" (inside E1)
E17. BehaviorExecutionSpecification "BehaviorExecSpec7" (inside E1)
E18. Lifeline "EntityAttributeMapper" (inside E1)
E19. BehaviorExecutionSpecification "BehaviorExecSpec8" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E2 to E4 "create(entityMapping, entity)"
R2. Message with messageSort=synchCall from E4 to E6 "createInsertStatement(entityMapping, entity)"
R3. Message with messageSort=createMessage from E6 to E8 "instantiateInsertStatement"
R4. Message with messageSort=synchCall from E6 to E8 "setTableName(entityMapping.dataSourceConfiguration.tableName)"
R5. Message with messageSort=synchCall from E6 to E12 "createFromEntityAttributes(entityMapping.attributes)"
R6. Message with messageSort=reply from E12 to E6 "columnNamesListStatement"
R7. Message with messageSort=synchCall from E6 to E8 "setColumnNamesListStatement(columnNamesListStatement)"
R8. Message with messageSort=synchCall from E6 to E14 "createFromEntity(entityMapping, entity)"
R9. Message with messageSort=reply from E14 to E6 "valuesStatement"
R10. Message with messageSort=synchCall from E6 to E8 "setValuesStatement(valuesStatement)"
R11. Message with messageSort=reply from E6 to E4 "insert"
R12. Message with messageSort=synchCall from E4 to E16 "executeStatement(connection, insert)"
R13. Message with messageSort=reply from E16 to E4 "statementExecutionResult"
R14. Message with messageSort=synchCall from E4 to E18 "setIdentifier(entityMapping, entity, statementExecutionResult.lastInsertId)"
