Draw the following UML diagram in UML XMI. It has 11 elements and 3 relationships.
Title: Persist entity

Elements:
E1. Interaction "Entity Int. - Persist entity"
E2. Lifeline "Actor" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E1)
E4. Lifeline ": entityRepository" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E1)
E6. Lifeline ": dataSource" (inside E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E10)
E8. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E11)
E9. CombinedFragment "CombinedFragment" (inside E1)
E10. InteractionOperand "InteractionOperand" (inside E9)
E11. InteractionOperand "InteractionOperand0" (inside E9)

Relationships:
R1. Message with messageSort=synchCall from E2 to E4 "save(entityMapping, entity)"
R2. Message with messageSort=synchCall from E4 to E6 "update(entityMapping, entity)"
R3. Message with messageSort=synchCall from E4 to E6 "insert(entityMapping, entity)"
