Draw the following UML diagram in UML XMI. It has 15 elements and 8 relationships.
Title: Validate entity

Elements:
E1. Interaction "Entity Int. - Validate entity"
E2. Lifeline "Actor" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E1)
E4. Lifeline "EntityValidator" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E1)
E6. CombinedFragment "CombinedFragment" (inside E1)
E7. InteractionOperand "InteractionOperand" (inside E6)
E8. CombinedFragment "CombinedFragment" (inside E7)
E9. InteractionOperand "InteractionOperand" (inside E8)
E10. Lifeline "ValidatorsRegistry" (inside E1)
E11. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E9)
E12. Lifeline ": validator" (inside E1)
E13. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E9)
E14. Lifeline ": entityValidationResult" (inside E1)
E15. BehaviorExecutionSpecification "BehaviorExecSpec2" (inside E9)

Relationships:
R1. Message with messageSort=synchCall from E4 to E10 "getValidator(validationRule.validatorName)"
R2. Message with messageSort=reply from E10 to E4 "validator"
R3. Message with messageSort=synchCall from E4 to E12 "validate(validationRule, value)"
R4. Message with messageSort=reply from E12 to E4 "validationResult"
R5. Message with messageSort=createMessage from E4 to E14 "createEntityValidationResult"
R6. Message with messageSort=synchCall from E4 to E14 "addValidationResult(validationResult)"
R7. Message with messageSort=synchCall from E2 to E4 "validate(entity, entityMapping)"
R8. Message with messageSort=reply from E4 to E2 "entityValidationResult"
