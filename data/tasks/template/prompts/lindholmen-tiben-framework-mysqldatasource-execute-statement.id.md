Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 17 elemen dan 13 hubungan.
Judul: MysqlDataSource - execute statement

Elemen:
E1. Interaction "MysqlDataSource Int. - Execute statement"
E2. Lifeline "Actor" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E1)
E4. Lifeline "Driver" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E1)
E6. Lifeline "statement : Statement" (di dalam E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E1)
E8. BehaviorExecutionSpecification "BehaviorExecSpec2" (di dalam E1)
E9. Lifeline "statementExecutionResult : StatementExecutionResult" (di dalam E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E16)
E11. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E17)
E12. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E17)
E13. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E17)
E14. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E16)
E15. CombinedFragment "CombinedFragment" (di dalam E1)
E16. InteractionOperand "InteractionOperand" (di dalam E15)
E17. InteractionOperand "InteractionOperand0" (di dalam E15)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E4 "executeStatement(connexion, statement)"
R2. Message dengan messageSort=createMessage dari E2 ke E6 "instantiateStatement"
R3. Message dengan messageSort=synchCall dari E4 ke E6 "toString"
R4. Message dengan messageSort=reply dari E6 ke E4 "statementString"
R5. Message dengan messageSort=synchCall dari E4 ke E6 "getStatementParameters()"
R6. Message dengan messageSort=reply dari E6 ke E4 "statementParameters"
R7. Message dengan messageSort=createMessage dari E4 ke E9 "instantiateStatementExecution"
R8. Message dengan messageSort=synchCall dari E4 ke E9 "setResultCollection(resultCollection)"
R9. Message dengan messageSort=synchCall dari E4 ke E9 "setSuccess(false)"
R10. Message dengan messageSort=synchCall dari E4 ke E9 "setErrorCode(errorCode)"
R11. Message dengan messageSort=synchCall dari E4 ke E9 "setErrorMessage(errorMessage)"
R12. Message dengan messageSort=reply dari E4 ke E2 "statementExecutionResult"
R13. Message dengan messageSort=synchCall dari E4 ke E9 "setSuccess(true)"
