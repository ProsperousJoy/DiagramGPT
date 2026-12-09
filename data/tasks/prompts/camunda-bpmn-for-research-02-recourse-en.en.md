Draw the following BPMN diagram in BPMN 2.0 XML. It has 21 elements and 20 relationships.
Title: 02-Recourse-en

Elements:
E1. participant "Recourse Clerk"
E2. task "check reasoning" (inside E1)
E3. task "close case" (inside E1)
E4. exclusiveGateway "OK?" (inside E1)
E5. intermediateCatchEvent with messageEventDefinition "disagreement letter received" (inside E1)
E6. endEvent "case closed" (inside E1)
E7. task "check case" (inside E1)
E8. task "send request for payment" (inside E1)
E9. task "send reminder" (inside E1)
E10. task "hand over to collection agency" (inside E1)
E11. exclusiveGateway "recourse possible?" (inside E1)
E12. eventBasedGateway (no label) (inside E1)
E13. startEvent with messageEventDefinition "probable recourse detected" (inside E1)
E14. intermediateCatchEvent with timerEventDefinition "Reminder is due" (inside E1)
E15. endEvent "case open" (inside E1)
E16. task "close case" (inside E1)
E17. task "make booking" (inside E1)
E18. task "close case" (inside E1)
E19. endEvent "case closed" (inside E1)
E20. intermediateCatchEvent with messageEventDefinition "Money received" (inside E1)
E21. endEvent "case closed" (inside E1)

Relationships:
R1. sequenceFlow from E13 to E7
R2. sequenceFlow from E7 to E11
R3. sequenceFlow from E11 to E8 "yes"
R4. sequenceFlow from E11 to E16 "no"
R5. sequenceFlow from E16 to E19
R6. sequenceFlow from E8 to E9
R7. sequenceFlow from E9 to E12
R8. sequenceFlow from E12 to E5
R9. sequenceFlow from E5 to E2
R10. sequenceFlow from E2 to E4
R11. sequenceFlow from E4 to E3 "yes"
R12. sequenceFlow from E3 to E6
R13. sequenceFlow from E12 to E14
R14. sequenceFlow from E14 to E10
R15. sequenceFlow from E4 to E10 "no"
R16. sequenceFlow from E10 to E15
R17. sequenceFlow from E12 to E20
R18. sequenceFlow from E20 to E17
R19. sequenceFlow from E17 to E18
R20. sequenceFlow from E18 to E21
