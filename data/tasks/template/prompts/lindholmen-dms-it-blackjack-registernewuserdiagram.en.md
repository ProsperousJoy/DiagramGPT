Draw the following UML diagram in UML XMI. It has 20 elements and 16 relationships.
Title: RegisterNewUserDiagram

Elements:
E1. Interaction "RegisterNewUserDiagram"
E2. Lifeline "Client" (inside E1)
E3. ActionExecutionSpecification "ValidateUserInput" (inside E1)
E4. ActionExecutionSpecification "ActionExecSpec0" (inside E1)
E5. ActionExecutionSpecification "ActionExecSpec3" (inside E18)
E6. ActionExecutionSpecification "ActionExecSpec3" (inside E20)
E7. Lifeline "server" (inside E1)
E8. ActionExecutionSpecification "ServerValidation" (inside E1)
E9. ActionExecutionSpecification "ActionExecSpec1" (inside E1)
E10. ActionExecutionSpecification "ActionExecSpec4" (inside E18)
E11. ActionExecutionSpecification "ActionExecSpec4" (inside E20)
E12. Lifeline "DB" (inside E1)
E13. ActionExecutionSpecification "ActionExecSpec" (inside E1)
E14. ActionExecutionSpecification "ActionExecSpec2" (inside E1)
E15. ActionExecutionSpecification "ActionExecSpec5" (inside E18)
E16. ActionExecutionSpecification "ActionExecSpec5" (inside E20)
E17. CombinedFragment "Positive case" (inside E1)
E18. InteractionOperand "InteractionOperand" (inside E17)
E19. CombinedFragment "CombinedFragment" (inside E1)
E20. InteractionOperand "InteractionOperand" (inside E19)

Relationships:
R1. Message with messageSort=synchCall from E2 to E7 "1:ValidateUserCredentials_Request"
R2. Message with messageSort=synchCall from E7 to E12 "2:ChechForExistingUser_Query"
R3. Message with messageSort=reply from E12 to E7 "3:ExistingUserWasFound_Result"
R4. Message with messageSort=reply from E7 to E2 "4:ValidationNegative_Reponse"
R5. Message with messageSort=synchCall from E2 to E7 "5:ValidateUserCredentials_Request"
R6. Message with messageSort=synchCall from E7 to E12 "6:CheckForExistingUser_Query"
R7. Message with messageSort=reply from E12 to E7 "7:ExistingUserWasNotFound_Result"
R8. Message with messageSort=reply from E7 to E2 "8:ValidationPositive_Reponse"
R9. Message with messageSort=synchCall from ? to ? "9:RegisterNewUser_Request"
R10. Message with messageSort=synchCall from ? to ? "10:CreateNewUserIfNotExists_Query"
R11. Message with messageSort=reply from ? to ? "11:Ok_Result"
R12. Message with messageSort=reply from ? to ? "12:Ok_Reponse"
R13. Message with messageSort=synchCall from ? to ? "13:RegisterNewUser_Request"
R14. Message with messageSort=synchCall from ? to ? "14:CreateNewUserIfNotExists_Query"
R15. Message with messageSort=reply from ? to ? "15:Fail_Result"
R16. Message with messageSort=reply from E7 to ? "16:Fail_Reponse"
