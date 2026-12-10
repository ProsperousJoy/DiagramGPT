Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 12 elemen dan 10 hubungan.
Judul: Column validation

Elemen:
E1. Interaction "Validation Int. - Column Validation"
E2. Lifeline "ValidatorFactory" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E1)
E4. Lifeline ": Validator" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E1)
E6. BehaviorExecutionSpecification "BehaviorExecSpec2" (di dalam E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec3" (di dalam E1)
E8. Lifeline ": ValidationResult" (di dalam E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec4" (di dalam E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec5" (di dalam E1)
E11. Lifeline "Actor" (di dalam E1)
E12. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E11 ke E2 "createFromValidationRule(validationRule)"
R2. Message dengan messageSort=createMessage dari E2 ke E4 "instanciateValidator"
R3. Message dengan messageSort=reply dari E2 ke E11 "validator"
R4. Message dengan messageSort=synchCall dari E2 ke E4 "setValidationRule(validationRule)"
R5. Message dengan messageSort=synchCall dari E11 ke E4 "setValue(value)"
R6. Message dengan messageSort=synchCall dari E11 ke E4 "validate()"
R7. Message dengan messageSort=createMessage dari E4 ke E8 "instanciate ValidationResult"
R8. Message dengan messageSort=synchCall dari E4 ke E8 "setResult(result)"
R9. Message dengan messageSort=synchCall dari E4 ke E8 "addValidationError(validationError)"
R10. Message dengan messageSort=reply dari E4 ke E11 "validationResult"
