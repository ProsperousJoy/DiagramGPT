Draw the following UML diagram in UML XMI. It has 17 elements and 13 relationships.
Title: MysqlDataSource - execute statement

Elements:
E1. Interaction "MysqlDataSource Int. - Execute statement"
E2. Lifeline "Actor" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E1)
E4. Lifeline "Driver" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E1)
E6. Lifeline "statement : Statement" (inside E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E1)
E8. BehaviorExecutionSpecification "BehaviorExecSpec2" (inside E1)
E9. Lifeline "statementExecutionResult : StatementExecutionResult" (inside E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E16)
E11. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E17)
E12. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E17)
E13. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E17)
E14. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E16)
E15. CombinedFragment "CombinedFragment" (inside E1)
E16. InteractionOperand "InteractionOperand" (inside E15)
E17. InteractionOperand "InteractionOperand0" (inside E15)

Relationships:
R1. Message with messageSort=synchCall from E2 to E4 "executeStatement(connexion, statement)"
R2. Message with messageSort=createMessage from E2 to E6 "instantiateStatement"
R3. Message with messageSort=synchCall from E4 to E6 "toString"
R4. Message with messageSort=reply from E6 to E4 "statementString"
R5. Message with messageSort=synchCall from E4 to E6 "getStatementParameters()"
R6. Message with messageSort=reply from E6 to E4 "statementParameters"
R7. Message with messageSort=createMessage from E4 to E9 "instantiateStatementExecution"
R8. Message with messageSort=synchCall from E4 to E9 "setResultCollection(resultCollection)"
R9. Message with messageSort=synchCall from E4 to E9 "setSuccess(false)"
R10. Message with messageSort=synchCall from E4 to E9 "setErrorCode(errorCode)"
R11. Message with messageSort=synchCall from E4 to E9 "setErrorMessage(errorMessage)"
R12. Message with messageSort=reply from E4 to E2 "statementExecutionResult"
R13. Message with messageSort=synchCall from E4 to E9 "setSuccess(true)"
