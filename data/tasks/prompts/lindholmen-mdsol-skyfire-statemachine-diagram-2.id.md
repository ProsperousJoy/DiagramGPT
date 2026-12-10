Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 18 elemen dan 21 hubungan.
Judul: StateMachine Diagram

Elemen:
E1. StateMachine "StateMachine1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial" (di dalam E2)
E4. State "Terminated" (di dalam E2)
E5. FinalState "FinalState" (di dalam E2)
E6. State "Initialized" (di dalam E2)
E7. State "WorkingStatus" (di dalam E2)
E8. Region "Region1" (di dalam E7)
E9. State "EmrBeingStarted" (di dalam E8)
E10. Pseudostate dengan kind=initial "Initial1" (di dalam E8)
E11. State "RunningWithValidSteps" (di dalam E8)
E12. State "Waiting" (di dalam E8)
E13. State "ValidStepsAdded" (di dalam E8)
E14. State "InvalidStepsAdded" (di dalam E2)
E15. State "Errors" (di dalam E2)
E16. State "ErrorWithInvalidKeys" (di dalam E2)
E17. State "InitializedWithInvalidKeys" (di dalam E2)
E18. State "ErrorWithInvalidStepId" (di dalam E2)

Hubungan:
R1. Transition dari E4 ke E5
R2. Transition dari E3 ke E6 "initializeWithValidKeys"
R3. Transition dari E10 ke E9 "startEmr"
R4. Transition dari E9 ke E11 "startUntilRunning"
R5. Transition dari E11 ke E12 "runUntilWaiting"
R6. Transition dari E9 ke E13 "addValidSteps"
R7. Transition dari E13 ke E11 "checkUntilRunning"
R8. Transition dari E14 ke E15 "checkUntilGettingErrors"
R9. Transition dari E12 ke E13 "addValidSteps"
R10. Transition dari E7 ke E14 "addInvalidSteps"
R11. Transition dari E11 ke E13 "addValidSteps"
R12. Transition dari E7 ke E4 "terminate"
R13. Transition dari E15 ke E5
R14. Transition dari E6 ke E7
R15. Transition dari E14 ke E14 "addValidSteps"
R16. Transition dari E13 ke E12 "checkStepsUntilComplete"
R17. Transition dari E7 ke E18 "checkInvalidStepId"
R18. Transition dari E16 ke E5
R19. Transition dari E3 ke E17 "initializeWithInvalidKeys"
R20. Transition dari E17 ke E16 "startEmrWithErrorStatus"
R21. Transition dari E18 ke E4 "terminate"
