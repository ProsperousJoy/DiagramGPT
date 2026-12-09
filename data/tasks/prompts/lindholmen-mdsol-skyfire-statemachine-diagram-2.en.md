Draw the following UML diagram in UML XMI. It has 18 elements and 21 relationships.
Title: StateMachine Diagram

Elements:
E1. StateMachine "StateMachine1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial" (inside E2)
E4. State "Terminated" (inside E2)
E5. FinalState "FinalState" (inside E2)
E6. State "Initialized" (inside E2)
E7. State "WorkingStatus" (inside E2)
E8. Region "Region1" (inside E7)
E9. State "EmrBeingStarted" (inside E8)
E10. Pseudostate with kind=initial "Initial1" (inside E8)
E11. State "RunningWithValidSteps" (inside E8)
E12. State "Waiting" (inside E8)
E13. State "ValidStepsAdded" (inside E8)
E14. State "InvalidStepsAdded" (inside E2)
E15. State "Errors" (inside E2)
E16. State "ErrorWithInvalidKeys" (inside E2)
E17. State "InitializedWithInvalidKeys" (inside E2)
E18. State "ErrorWithInvalidStepId" (inside E2)

Relationships:
R1. Transition from E4 to E5
R2. Transition from E3 to E6 "initializeWithValidKeys"
R3. Transition from E10 to E9 "startEmr"
R4. Transition from E9 to E11 "startUntilRunning"
R5. Transition from E11 to E12 "runUntilWaiting"
R6. Transition from E9 to E13 "addValidSteps"
R7. Transition from E13 to E11 "checkUntilRunning"
R8. Transition from E14 to E15 "checkUntilGettingErrors"
R9. Transition from E12 to E13 "addValidSteps"
R10. Transition from E7 to E14 "addInvalidSteps"
R11. Transition from E11 to E13 "addValidSteps"
R12. Transition from E7 to E4 "terminate"
R13. Transition from E15 to E5
R14. Transition from E6 to E7
R15. Transition from E14 to E14 "addValidSteps"
R16. Transition from E13 to E12 "checkStepsUntilComplete"
R17. Transition from E7 to E18 "checkInvalidStepId"
R18. Transition from E16 to E5
R19. Transition from E3 to E17 "initializeWithInvalidKeys"
R20. Transition from E17 to E16 "startEmrWithErrorStatus"
R21. Transition from E18 to E4 "terminate"
