Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 20 elemen dan 16 hubungan.
Judul: RegisterNewUserDiagram

Elemen:
E1. Interaction "RegisterNewUserDiagram"
E2. Lifeline "Client" (di dalam E1)
E3. ActionExecutionSpecification "ValidateUserInput" (di dalam E1)
E4. ActionExecutionSpecification "ActionExecSpec0" (di dalam E1)
E5. ActionExecutionSpecification "ActionExecSpec3" (di dalam E18)
E6. ActionExecutionSpecification "ActionExecSpec3" (di dalam E20)
E7. Lifeline "server" (di dalam E1)
E8. ActionExecutionSpecification "ServerValidation" (di dalam E1)
E9. ActionExecutionSpecification "ActionExecSpec1" (di dalam E1)
E10. ActionExecutionSpecification "ActionExecSpec4" (di dalam E18)
E11. ActionExecutionSpecification "ActionExecSpec4" (di dalam E20)
E12. Lifeline "DB" (di dalam E1)
E13. ActionExecutionSpecification "ActionExecSpec" (di dalam E1)
E14. ActionExecutionSpecification "ActionExecSpec2" (di dalam E1)
E15. ActionExecutionSpecification "ActionExecSpec5" (di dalam E18)
E16. ActionExecutionSpecification "ActionExecSpec5" (di dalam E20)
E17. CombinedFragment "Positive case" (di dalam E1)
E18. InteractionOperand "InteractionOperand" (di dalam E17)
E19. CombinedFragment "CombinedFragment" (di dalam E1)
E20. InteractionOperand "InteractionOperand" (di dalam E19)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E7 "1:ValidateUserCredentials_Request"
R2. Message dengan messageSort=synchCall dari E7 ke E12 "2:ChechForExistingUser_Query"
R3. Message dengan messageSort=reply dari E12 ke E7 "3:ExistingUserWasFound_Result"
R4. Message dengan messageSort=reply dari E7 ke E2 "4:ValidationNegative_Reponse"
R5. Message dengan messageSort=synchCall dari E2 ke E7 "5:ValidateUserCredentials_Request"
R6. Message dengan messageSort=synchCall dari E7 ke E12 "6:CheckForExistingUser_Query"
R7. Message dengan messageSort=reply dari E12 ke E7 "7:ExistingUserWasNotFound_Result"
R8. Message dengan messageSort=reply dari E7 ke E2 "8:ValidationPositive_Reponse"
R9. Message dengan messageSort=synchCall dari ? ke ? "9:RegisterNewUser_Request"
R10. Message dengan messageSort=synchCall dari ? ke ? "10:CreateNewUserIfNotExists_Query"
R11. Message dengan messageSort=reply dari ? ke ? "11:Ok_Result"
R12. Message dengan messageSort=reply dari ? ke ? "12:Ok_Reponse"
R13. Message dengan messageSort=synchCall dari ? ke ? "13:RegisterNewUser_Request"
R14. Message dengan messageSort=synchCall dari ? ke ? "14:CreateNewUserIfNotExists_Query"
R15. Message dengan messageSort=reply dari ? ke ? "15:Fail_Result"
R16. Message dengan messageSort=reply dari E7 ke ? "16:Fail_Reponse"
