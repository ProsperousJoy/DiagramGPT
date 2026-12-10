Draw the following BPMN diagram in BPMN 2.0 XML. It has 27 elements and 25 relationships.
Title: C.1.0

Elements:
E1. participant "Team-Assistant"
E2. lane (no label) (inside E1)
E3. intermediateCatchEvent with timerEventDefinition "7 days" (inside E2)
E4. endEvent (no label) (inside E2)
E5. task "Scan Invoice" (inside E2)
E6. task "Archive original" (inside E2)
E7. task "Assign approver" (inside E2)
E8. eventBasedGateway (no label) (inside E2)
E9. startEvent with messageEventDefinition "Invoice received" (inside E2)
E10. intermediateCatchEvent with messageEventDefinition "Approver to be assigned" (inside E2)
E11. task "Review and document result" (inside E2)
E12. intermediateCatchEvent with messageEventDefinition "Invoice review needed" (inside E2)
E13. endEvent (no label) (inside E2)
E14. participant "Process Engine - Invoice Receipt"
E15. lane "Team Assistant" (inside E14)
E16. userTask "Assign Approver" (inside E15)
E17. userTask "Rechnung klären" (inside E15)
E18. exclusiveGateway "Review successful?" (inside E15)
E19. startEvent with messageEventDefinition "Invoice received" (inside E15)
E20. endEvent "Invoice not processed" (inside E15)
E21. lane "Approver" (inside E14)
E22. userTask "Approve Invoice" (inside E21)
E23. exclusiveGateway "Invoice approved?" (inside E21)
E24. lane "Accountant" (inside E14)
E25. userTask "Prepare Bank Transfer" (inside E24)
E26. serviceTask "Archive Invoice" (inside E24)
E27. endEvent "Invoice processed" (inside E24)

Relationships:
R1. messageFlow from E11 to E17
R2. messageFlow from E7 to E16
R3. messageFlow from E5 to E19
R4. messageFlow from E16 to E10
R5. messageFlow from E17 to E12
R6. sequenceFlow from E8 to E3
R7. sequenceFlow from E6 to E10
R8. sequenceFlow from E10 to E7
R9. sequenceFlow from E5 to E6
R10. sequenceFlow from E8 to E12
R11. sequenceFlow from E11 to E13
R12. sequenceFlow from E12 to E11
R13. sequenceFlow from E3 to E4
R14. sequenceFlow from E7 to E8
R15. sequenceFlow from E9 to E5
R16. sequenceFlow from E23 to E25 "yes"
R17. sequenceFlow from E23 to E17 "no"
R18. sequenceFlow from E18 to E22 "yes"
R19. sequenceFlow from E18 to E20 "no"
R20. sequenceFlow from E22 to E23
R21. sequenceFlow from E17 to E18
R22. sequenceFlow from E16 to E22
R23. sequenceFlow from E25 to E26
R24. sequenceFlow from E26 to E27
R25. sequenceFlow from E19 to E16
