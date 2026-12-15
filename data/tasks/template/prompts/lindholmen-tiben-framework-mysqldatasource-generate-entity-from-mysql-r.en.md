Draw the following UML diagram in UML XMI. It has 13 elements and 9 relationships.
Title: MysqlDataSource - Generate Entity from mysql row

Elements:
E1. Interaction "MysqlDataSource Int. - Generate entity from mysql row"
E2. Lifeline "Actor" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E1)
E4. Lifeline "rowToEntityConverter : RowToEntityConverter" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E1)
E6. BehaviorExecutionSpecification "BehaviorExecSpec2" (inside E1)
E7. Lifeline "EntityAttributeMapper" (inside E1)
E8. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E13)
E9. BehaviorExecutionSpecification "BehaviorExecSpec3" (inside E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec4" (inside E1)
E11. Lifeline "entity : Entity" (inside E1)
E12. CombinedFragment "CombinedFragment" (inside E1)
E13. InteractionOperand "InteractionOperand" (inside E12)

Relationships:
R1. Message with messageSort=createMessage from E2 to E4 "instantiateEntityFactory"
R2. Message with messageSort=synchCall from E2 to E4 "setEntityMapping(entityMapping)"
R3. Message with messageSort=synchCall from E2 to E4 "convert(row)"
R4. Message with messageSort=createMessage from E4 to E11 "instantiateEntitySpecifiedInEntityMapping"
R5. Message with messageSort=synchCall from E4 to E7 "setAttributeValue(columnName, columnValue)"
R6. Message with messageSort=reply from E4 to E2 "entity"
R7. Message with messageSort=createMessage from E4 to E7 "7:instantiateMysqlEntityAttributeMapper"
R8. Message with messageSort=synchCall from E4 to E7 "8:setEntity(entity)"
R9. Message with messageSort=synchCall from E4 to E7 "9:setEntityMapping(entityMapping)"
