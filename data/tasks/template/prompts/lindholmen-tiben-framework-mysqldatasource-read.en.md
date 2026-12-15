Draw the following UML diagram in UML XMI. It has 26 elements and 23 relationships.
Title: MysqlDataSource - read

Elements:
E1. Interaction "MysqlDataSource Int. - Read"
E2. Lifeline "Actor" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E1)
E4. Lifeline ": mysqlDataSource" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E1)
E6. Lifeline "StatementFactory" (inside E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E1)
E8. Lifeline "select : SelectStatement" (inside E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec2" (inside E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec5" (inside E1)
E11. BehaviorExecutionSpecification "BehaviorExecSpec9" (inside E1)
E12. BehaviorExecutionSpecification "BehaviorExecSpec10" (inside E1)
E13. Lifeline "SelectExpr" (inside E1)
E14. BehaviorExecutionSpecification "BehaviorExecSpec6" (inside E1)
E15. Lifeline "WhereConditions" (inside E1)
E16. BehaviorExecutionSpecification "BehaviorExecSpec7" (inside E1)
E17. Lifeline "OrderByStatement" (inside E1)
E18. BehaviorExecutionSpecification "BehaviorExecSpec8" (inside E1)
E19. Lifeline "LimitStatement" (inside E1)
E20. BehaviorExecutionSpecification "BehaviorExecSpec11" (inside E1)
E21. Lifeline "Driver" (inside E1)
E22. BehaviorExecutionSpecification "BehaviorExecSpec13" (inside E1)
E23. Lifeline ": EntityCollection" (inside E1)
E24. BehaviorExecutionSpecification "BehaviorExecSpec15" (inside E1)
E25. Lifeline "rowToEntityConverter : RowToEntityConverter" (inside E1)
E26. BehaviorExecutionSpecification "BehaviorExecSpec16" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E2 to E4 "read(entityMapping, criteriaSet)"
R2. Message with messageSort=createMessage from E6 to E8 "instanciate new select statement"
R3. Message with messageSort=synchCall from E6 to E8 "setSelectExpr(selectExpr)"
R4. Message with messageSort=synchCall from E6 to E8 "setWhereConditions(whereConditions)"
R5. Message with messageSort=synchCall from E6 to E13 "createFromEntityAttributes(entityMapping.attributes)"
R6. Message with messageSort=reply from E13 to E6 "6:selectExpr"
R7. Message with messageSort=synchCall from E6 to E15 "createFromCriteriaSet(entityMapping, criteriaSet)"
R8. Message with messageSort=reply from E15 to E6 "whereConditions"
R9. Message with messageSort=synchCall from E6 to E17 "createFromOrderCriterias(entityMapping, criteriaSet.orderCriterias)"
R10. Message with messageSort=synchCall from E6 to E8 "setTableReferences(entityMapping.dataSourceConfiguration.tableName)"
R11. Message with messageSort=synchCall from E4 to E4 "createSelectStatementFromCriteriaSet(entityMapping, criteriaSet)"
R12. Message with messageSort=reply from E17 to E4 "orderByStatement"
R13. Message with messageSort=synchCall from E4 to E8 "setOrderByStatement(orderByStatement)"
R14. Message with messageSort=synchCall from E4 to E19 "createFromLimitCriteria(criteriaSet.limitCriteria)"
R15. Message with messageSort=reply from E19 to E4 "limitStatement"
R16. Message with messageSort=reply from E4 to E4 "select"
R17. Message with messageSort=synchCall from E4 to E21 "executeStatement(connection, statement)"
R18. Message with messageSort=createMessage from E4 to E23 "instantiateEntityCollection"
R19. Message with messageSort=synchCall from E4 to E23 "defineAsProxyOf(statementExecutionResult.rowCollection, rowToEntityConverter)"
R20. Message with messageSort=createMessage from E4 to E25 "instantiateRowToEntityConverter"
R21. Message with messageSort=synchCall from E4 to E25 "setEntityMapping(entityMapping)"
R22. Message with messageSort=reply from E4 to E2 "entityCollection"
R23. Message with messageSort=reply from E21 to E4 "statementResult"
