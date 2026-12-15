Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 26 elemen dan 23 hubungan.
Judul: MysqlDataSource - read

Elemen:
E1. Interaction "MysqlDataSource Int. - Read"
E2. Lifeline "Actor" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E1)
E4. Lifeline ": mysqlDataSource" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E1)
E6. Lifeline "StatementFactory" (di dalam E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E1)
E8. Lifeline "select : SelectStatement" (di dalam E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec2" (di dalam E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec5" (di dalam E1)
E11. BehaviorExecutionSpecification "BehaviorExecSpec9" (di dalam E1)
E12. BehaviorExecutionSpecification "BehaviorExecSpec10" (di dalam E1)
E13. Lifeline "SelectExpr" (di dalam E1)
E14. BehaviorExecutionSpecification "BehaviorExecSpec6" (di dalam E1)
E15. Lifeline "WhereConditions" (di dalam E1)
E16. BehaviorExecutionSpecification "BehaviorExecSpec7" (di dalam E1)
E17. Lifeline "OrderByStatement" (di dalam E1)
E18. BehaviorExecutionSpecification "BehaviorExecSpec8" (di dalam E1)
E19. Lifeline "LimitStatement" (di dalam E1)
E20. BehaviorExecutionSpecification "BehaviorExecSpec11" (di dalam E1)
E21. Lifeline "Driver" (di dalam E1)
E22. BehaviorExecutionSpecification "BehaviorExecSpec13" (di dalam E1)
E23. Lifeline ": EntityCollection" (di dalam E1)
E24. BehaviorExecutionSpecification "BehaviorExecSpec15" (di dalam E1)
E25. Lifeline "rowToEntityConverter : RowToEntityConverter" (di dalam E1)
E26. BehaviorExecutionSpecification "BehaviorExecSpec16" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E4 "read(entityMapping, criteriaSet)"
R2. Message dengan messageSort=createMessage dari E6 ke E8 "instanciate new select statement"
R3. Message dengan messageSort=synchCall dari E6 ke E8 "setSelectExpr(selectExpr)"
R4. Message dengan messageSort=synchCall dari E6 ke E8 "setWhereConditions(whereConditions)"
R5. Message dengan messageSort=synchCall dari E6 ke E13 "createFromEntityAttributes(entityMapping.attributes)"
R6. Message dengan messageSort=reply dari E13 ke E6 "6:selectExpr"
R7. Message dengan messageSort=synchCall dari E6 ke E15 "createFromCriteriaSet(entityMapping, criteriaSet)"
R8. Message dengan messageSort=reply dari E15 ke E6 "whereConditions"
R9. Message dengan messageSort=synchCall dari E6 ke E17 "createFromOrderCriterias(entityMapping, criteriaSet.orderCriterias)"
R10. Message dengan messageSort=synchCall dari E6 ke E8 "setTableReferences(entityMapping.dataSourceConfiguration.tableName)"
R11. Message dengan messageSort=synchCall dari E4 ke E4 "createSelectStatementFromCriteriaSet(entityMapping, criteriaSet)"
R12. Message dengan messageSort=reply dari E17 ke E4 "orderByStatement"
R13. Message dengan messageSort=synchCall dari E4 ke E8 "setOrderByStatement(orderByStatement)"
R14. Message dengan messageSort=synchCall dari E4 ke E19 "createFromLimitCriteria(criteriaSet.limitCriteria)"
R15. Message dengan messageSort=reply dari E19 ke E4 "limitStatement"
R16. Message dengan messageSort=reply dari E4 ke E4 "select"
R17. Message dengan messageSort=synchCall dari E4 ke E21 "executeStatement(connection, statement)"
R18. Message dengan messageSort=createMessage dari E4 ke E23 "instantiateEntityCollection"
R19. Message dengan messageSort=synchCall dari E4 ke E23 "defineAsProxyOf(statementExecutionResult.rowCollection, rowToEntityConverter)"
R20. Message dengan messageSort=createMessage dari E4 ke E25 "instantiateRowToEntityConverter"
R21. Message dengan messageSort=synchCall dari E4 ke E25 "setEntityMapping(entityMapping)"
R22. Message dengan messageSort=reply dari E4 ke E2 "entityCollection"
R23. Message dengan messageSort=reply dari E21 ke E4 "statementResult"
