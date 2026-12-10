Draw the following BPMN diagram in BPMN 2.0 XML. It has 23 elements and 27 relationships.
Title: 03-Credit-scoring-en

Elements:
E1. participant "credit scoring frontend (bank)"
E2. participant "credit scoring (bank)"
E3. task "report delay" (inside E2)
E4. intermediateCatchEvent with messageEventDefinition "delay information received" (inside E2)
E5. intermediateCatchEvent with messageEventDefinition "credit score received" (inside E2)
E6. task "request credit score" (inside E2)
E7. task "send credit score" (inside E2)
E8. eventBasedGateway (no label) (inside E2)
E9. exclusiveGateway (no label) (inside E2)
E10. startEvent with messageEventDefinition "scoring request received" (inside E2)
E11. endEvent "scoring request handled" (inside E2)
E12. intermediateCatchEvent with messageEventDefinition "credit score received" (inside E2)
E13. participant "scoring service"
E14. task "send credit score" (inside E13)
E15. task "compute credit score (level 1)" (inside E13)
E16. exclusiveGateway "score available?" (inside E13)
E17. exclusiveGateway (no label) (inside E13)
E18. startEvent with messageEventDefinition "scoring request received" (inside E13)
E19. endEvent "scoring request handled" (inside E13)
E20. task "report delay" (inside E13)
E21. task "compute credit score (level 2)" (inside E13)
E22. task "send credit score" (inside E13)
E23. textAnnotation "inkl. ID for message queueing" (inside E13)

Relationships:
R1. messageFlow from E1 to E10
R2. messageFlow from E3 to E1
R3. messageFlow from E7 to E1
R4. messageFlow from E6 to E18
R5. messageFlow from E14 to E12
R6. messageFlow from E22 to E5
R7. messageFlow from E20 to E4
R8. sequenceFlow from E10 to E6
R9. sequenceFlow from E5 to E9
R10. sequenceFlow from E12 to E9
R11. sequenceFlow from E9 to E7
R12. sequenceFlow from E7 to E11
R13. sequenceFlow from E4 to E3
R14. sequenceFlow from E3 to E5
R15. sequenceFlow from E6 to E8
R16. sequenceFlow from E8 to E4
R17. sequenceFlow from E8 to E12
R18. sequenceFlow from E16 to E20 "no"
R19. sequenceFlow from E16 to E14 "yes"
R20. sequenceFlow from E17 to E19
R21. sequenceFlow from E22 to E17
R22. sequenceFlow from E14 to E17
R23. sequenceFlow from E21 to E22
R24. sequenceFlow from E20 to E21
R25. sequenceFlow from E15 to E16
R26. sequenceFlow from E18 to E15
R27. association from E20 to E23
