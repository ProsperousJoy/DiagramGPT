Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 25 elemen dan 23 hubungan.
Judul: 4. Evaluate Laws

Elemen:
E1. Interaction "2.2.4 - 2.2.11 Law Evaluation"
E2. Lifeline "Lifeline" (di dalam E1)
E3. ActionExecutionSpecification "ActionExecSpec" (di dalam E1)
E4. ActionExecutionSpecification "ActionExecSpec8" (di dalam E1)
E5. ActionExecutionSpecification "ActionExecSpec9" (di dalam E1)
E6. Lifeline "Lifeline0" (di dalam E1)
E7. ActionExecutionSpecification "ActionExecSpec0" (di dalam E1)
E8. Lifeline "Lifeline1" (di dalam E1)
E9. ActionExecutionSpecification "ActionExecSpec1" (di dalam E1)
E10. ActionExecutionSpecification "ActionExecSpec3" (di dalam E1)
E11. ActionExecutionSpecification "ActionExecSpec4" (di dalam E1)
E12. Lifeline "Lifeline2" (di dalam E1)
E13. ActionExecutionSpecification "ActionExecSpec5" (di dalam E1)
E14. ActionExecutionSpecification "ActionExecSpec6" (di dalam E1)
E15. ActionExecutionSpecification "ActionExecSpec7" (di dalam E1)
E16. ActionExecutionSpecification "ActionExecSpec10" (di dalam E1)
E17. CombinedFragment "CombinedFragment" (di dalam E1)
E18. InteractionOperand "InteractionOperand" (di dalam E17)
E19. InteractionOperand "InteractionOperand1" (di dalam E17)
E20. InteractionOperand "InteractionOperand2" (di dalam E17)
E21. InteractionOperand "InteractionOperand3" (di dalam E17)
E22. InteractionOperand "InteractionOperand4" (di dalam E17)
E23. InteractionOperand "InteractionOperand5" (di dalam E17)
E24. InteractionOperand "InteractionOperand6" (di dalam E17)
E25. InteractionOperand "InteractionOperand7" (di dalam E17)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E6 "showLawView_Message"
R2. Message dengan messageSort=synchCall dari E6 ke E8 "getLawComment_Message"
R3. Message dengan messageSort=asynchCall dari E8 ke ? "getChangesData_Message"
R4. Message dengan messageSort=asynchCall dari E8 ke E8 "getVersionsPerYearData_Message"
R5. Message dengan messageSort=asynchCall dari ? ke ? "getComplexityData_Message"
R6. Message dengan messageSort=asynchCall dari ? ke ? "getMaintananceActionsData_Message"
R7. Message dengan messageSort=asynchCall dari ? ke ? "getGrowthData_Message"
R8. Message dengan messageSort=asynchCall dari ? ke ? "getWorkRateData_Message"
R9. Message dengan messageSort=asynchCall dari E8 ke ? "getGrowthData_Message0"
R10. Message dengan messageSort=asynchCall dari ? ke ? "getNumberData_Message"
R11. Message dengan messageSort=asynchCall dari ? ke ? "getNumOpEstData_Message"
R12. Message dengan messageSort=reply dari ? ke E6 "graphData"
R13. Message dengan messageSort=synchCall dari E6 ke E8 "getLawValidity_Message"
R14. Message dengan messageSort=reply dari E8 ke E6 "validity"
R15. Message dengan messageSort=synchCall dari E6 ke E8 "getLawComment_Message0"
R16. Message dengan messageSort=reply dari E8 ke E6 "comment"
R17. Message dengan messageSort=synchCall dari E6 ke E12 "setLawData_Message"
R18. Message dengan messageSort=synchCall dari E6 ke E12 "redraw_Message"
R19. Message dengan messageSort=synchCall dari E6 ke E12 "show_Message"
R20. Message dengan messageSort=synchCall dari E6 ke E2 "hide_Message"
R21. Message dengan messageSort=asynchCall dari E12 ke E6 "saveLawEvaluation_Message"
R22. Message dengan messageSort=synchCall dari E6 ke E2 "show_Message0"
R23. Message dengan messageSort=synchCall dari E6 ke E12 "hide_Message0"
