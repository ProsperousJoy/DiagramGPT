Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 15 elemen dan 8 hubungan.
Judul: Validate entity

Elemen:
E1. Interaction "Entity Int. - Validate entity"
E2. Lifeline "Actor" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E1)
E4. Lifeline "EntityValidator" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E1)
E6. CombinedFragment "CombinedFragment" (di dalam E1)
E7. InteractionOperand "InteractionOperand" (di dalam E6)
E8. CombinedFragment "CombinedFragment" (di dalam E7)
E9. InteractionOperand "InteractionOperand" (di dalam E8)
E10. Lifeline "ValidatorsRegistry" (di dalam E1)
E11. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E9)
E12. Lifeline ": validator" (di dalam E1)
E13. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E9)
E14. Lifeline ": entityValidationResult" (di dalam E1)
E15. BehaviorExecutionSpecification "BehaviorExecSpec2" (di dalam E9)

Hubungan:
R1. Message dengan messageSort=synchCall dari E4 ke E10 "getValidator(validationRule.validatorName)"
R2. Message dengan messageSort=reply dari E10 ke E4 "validator"
R3. Message dengan messageSort=synchCall dari E4 ke E12 "validate(validationRule, value)"
R4. Message dengan messageSort=reply dari E12 ke E4 "validationResult"
R5. Message dengan messageSort=createMessage dari E4 ke E14 "createEntityValidationResult"
R6. Message dengan messageSort=synchCall dari E4 ke E14 "addValidationResult(validationResult)"
R7. Message dengan messageSort=synchCall dari E2 ke E4 "validate(entity, entityMapping)"
R8. Message dengan messageSort=reply dari E4 ke E2 "entityValidationResult"
