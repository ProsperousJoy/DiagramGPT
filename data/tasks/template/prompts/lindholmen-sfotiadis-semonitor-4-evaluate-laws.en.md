Draw the following UML diagram in UML XMI. It has 25 elements and 23 relationships.
Title: 4. Evaluate Laws

Elements:
E1. Interaction "2.2.4 - 2.2.11 Law Evaluation"
E2. Lifeline "Lifeline" (inside E1)
E3. ActionExecutionSpecification "ActionExecSpec" (inside E1)
E4. ActionExecutionSpecification "ActionExecSpec8" (inside E1)
E5. ActionExecutionSpecification "ActionExecSpec9" (inside E1)
E6. Lifeline "Lifeline0" (inside E1)
E7. ActionExecutionSpecification "ActionExecSpec0" (inside E1)
E8. Lifeline "Lifeline1" (inside E1)
E9. ActionExecutionSpecification "ActionExecSpec1" (inside E1)
E10. ActionExecutionSpecification "ActionExecSpec3" (inside E1)
E11. ActionExecutionSpecification "ActionExecSpec4" (inside E1)
E12. Lifeline "Lifeline2" (inside E1)
E13. ActionExecutionSpecification "ActionExecSpec5" (inside E1)
E14. ActionExecutionSpecification "ActionExecSpec6" (inside E1)
E15. ActionExecutionSpecification "ActionExecSpec7" (inside E1)
E16. ActionExecutionSpecification "ActionExecSpec10" (inside E1)
E17. CombinedFragment "CombinedFragment" (inside E1)
E18. InteractionOperand "InteractionOperand" (inside E17)
E19. InteractionOperand "InteractionOperand1" (inside E17)
E20. InteractionOperand "InteractionOperand2" (inside E17)
E21. InteractionOperand "InteractionOperand3" (inside E17)
E22. InteractionOperand "InteractionOperand4" (inside E17)
E23. InteractionOperand "InteractionOperand5" (inside E17)
E24. InteractionOperand "InteractionOperand6" (inside E17)
E25. InteractionOperand "InteractionOperand7" (inside E17)

Relationships:
R1. Message with messageSort=synchCall from E2 to E6 "showLawView_Message"
R2. Message with messageSort=synchCall from E6 to E8 "getLawComment_Message"
R3. Message with messageSort=asynchCall from E8 to ? "getChangesData_Message"
R4. Message with messageSort=asynchCall from E8 to E8 "getVersionsPerYearData_Message"
R5. Message with messageSort=asynchCall from ? to ? "getComplexityData_Message"
R6. Message with messageSort=asynchCall from ? to ? "getMaintananceActionsData_Message"
R7. Message with messageSort=asynchCall from ? to ? "getGrowthData_Message"
R8. Message with messageSort=asynchCall from ? to ? "getWorkRateData_Message"
R9. Message with messageSort=asynchCall from E8 to ? "getGrowthData_Message0"
R10. Message with messageSort=asynchCall from ? to ? "getNumberData_Message"
R11. Message with messageSort=asynchCall from ? to ? "getNumOpEstData_Message"
R12. Message with messageSort=reply from ? to E6 "graphData"
R13. Message with messageSort=synchCall from E6 to E8 "getLawValidity_Message"
R14. Message with messageSort=reply from E8 to E6 "validity"
R15. Message with messageSort=synchCall from E6 to E8 "getLawComment_Message0"
R16. Message with messageSort=reply from E8 to E6 "comment"
R17. Message with messageSort=synchCall from E6 to E12 "setLawData_Message"
R18. Message with messageSort=synchCall from E6 to E12 "redraw_Message"
R19. Message with messageSort=synchCall from E6 to E12 "show_Message"
R20. Message with messageSort=synchCall from E6 to E2 "hide_Message"
R21. Message with messageSort=asynchCall from E12 to E6 "saveLawEvaluation_Message"
R22. Message with messageSort=synchCall from E6 to E2 "show_Message0"
R23. Message with messageSort=synchCall from E6 to E12 "hide_Message0"
