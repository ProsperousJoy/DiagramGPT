Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 13 elemen dan 9 hubungan.
Judul: MysqlDataSource - Generate Entity from mysql row

Elemen:
E1. Interaction "MysqlDataSource Int. - Generate entity from mysql row"
E2. Lifeline "Actor" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E1)
E4. Lifeline "rowToEntityConverter : RowToEntityConverter" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E1)
E6. BehaviorExecutionSpecification "BehaviorExecSpec2" (di dalam E1)
E7. Lifeline "EntityAttributeMapper" (di dalam E1)
E8. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E13)
E9. BehaviorExecutionSpecification "BehaviorExecSpec3" (di dalam E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec4" (di dalam E1)
E11. Lifeline "entity : Entity" (di dalam E1)
E12. CombinedFragment "CombinedFragment" (di dalam E1)
E13. InteractionOperand "InteractionOperand" (di dalam E12)

Hubungan:
R1. Message dengan messageSort=createMessage dari E2 ke E4 "instantiateEntityFactory"
R2. Message dengan messageSort=synchCall dari E2 ke E4 "setEntityMapping(entityMapping)"
R3. Message dengan messageSort=synchCall dari E2 ke E4 "convert(row)"
R4. Message dengan messageSort=createMessage dari E4 ke E11 "instantiateEntitySpecifiedInEntityMapping"
R5. Message dengan messageSort=synchCall dari E4 ke E7 "setAttributeValue(columnName, columnValue)"
R6. Message dengan messageSort=reply dari E4 ke E2 "entity"
R7. Message dengan messageSort=createMessage dari E4 ke E7 "7:instantiateMysqlEntityAttributeMapper"
R8. Message dengan messageSort=synchCall dari E4 ke E7 "8:setEntity(entity)"
R9. Message dengan messageSort=synchCall dari E4 ke E7 "9:setEntityMapping(entityMapping)"
