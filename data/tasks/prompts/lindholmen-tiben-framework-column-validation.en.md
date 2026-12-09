Draw the following UML diagram in UML XMI. It has 12 elements and 10 relationships.
Title: Column validation

Elements:
E1. Interaction "Validation Int. - Column Validation"
E2. Lifeline "ValidatorFactory" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E1)
E4. Lifeline ": Validator" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E1)
E6. BehaviorExecutionSpecification "BehaviorExecSpec2" (inside E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec3" (inside E1)
E8. Lifeline ": ValidationResult" (inside E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec4" (inside E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec5" (inside E1)
E11. Lifeline "Actor" (inside E1)
E12. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E11 to E2 "createFromValidationRule(validationRule)"
R2. Message with messageSort=createMessage from E2 to E4 "instanciateValidator"
R3. Message with messageSort=reply from E2 to E11 "validator"
R4. Message with messageSort=synchCall from E2 to E4 "setValidationRule(validationRule)"
R5. Message with messageSort=synchCall from E11 to E4 "setValue(value)"
R6. Message with messageSort=synchCall from E11 to E4 "validate()"
R7. Message with messageSort=createMessage from E4 to E8 "instanciate ValidationResult"
R8. Message with messageSort=synchCall from E4 to E8 "setResult(result)"
R9. Message with messageSort=synchCall from E4 to E8 "addValidationError(validationError)"
R10. Message with messageSort=reply from E4 to E11 "validationResult"
