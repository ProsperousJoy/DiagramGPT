Draw the following BPMN diagram in BPMN 2.0 XML. It has 34 elements and 29 relationships.
Title: B.1.0

Elements:
E1. participant "Participant"
E2. task "Abstract Task 1" (inside E1)
E3. userTask "User Task 2" (inside E1)
E4. serviceTask "Service Task 3" (inside E1)
E5. endEvent "End Event None 1" (inside E1)
E6. startEvent with timerEventDefinition "Start Event Timer" (inside E1)
E7. textAnnotation "Text Annotation" (inside E8)
E8. participant "Pool"
E9. lane "Lane 1" (inside E8)
E10. callActivity "Call Activity - Expanded" (inside E9)
E11. task "Abstract Task 4"
E12. callActivity "Call Activity Collapsed" (inside E9)
E13. endEvent "End Event None 2"
E14. startEvent "Start Event None 1"
E15. parallelGateway "Parallel Gateway Divergence" (inside E9)
E16. exclusiveGateway "Exclusive Gateway Divergence 1" (inside E9)
E17. exclusiveGateway "Exclusive Gateway Convergence 1" (inside E9)
E18. endEvent with messageEventDefinition "End Event Message" (inside E9)
E19. startEvent with messageEventDefinition "Start Event Message" (inside E9)
E20. callActivity "Call Activity Calling a Global Task" (inside E9)
E21. lane "Lane 2" (inside E8)
E22. group "Group"
E23. subProcess "Sub Process - Expanded" (inside E21)
E24. task "Abstract Task 6" (inside E23)
E25. userTask "User Task 5" (inside E21)
E26. subProcess "Collapsed Sub-Process" (inside E21)
E27. exclusiveGateway "Exclusive Gateway Divergence 2" (inside E21)
E28. exclusiveGateway "Exclusive Gateway Convergence 2" (inside E21)
E29. endEvent "End Event None 3" (inside E23)
E30. startEvent "Start Event None 2" (inside E23)
E31. endEvent with terminateEventDefinition "End Event Terminate" (inside E21)
E32. dataObjectReference "Data Object" (inside E8)
E33. serviceTask "Service Task 7" (inside E21)
E34. dataStoreReference "Data Store Reference" (inside E8)

Relationships:
R1. sequenceFlow from E14 to E11
R2. sequenceFlow from E11 to E13
R3. sequenceFlow from E6 to E2
R4. sequenceFlow from E2 to E3
R5. sequenceFlow from E3 to E4
R6. sequenceFlow from E4 to E5
R7. sequenceFlow from E30 to E24
R8. sequenceFlow from E24 to E29
R9. dataInputAssociation from E32 to E33
R10. dataOutputAssociation from E33 to E34
R11. sequenceFlow from E19 to E15
R12. sequenceFlow from E15 to E25
R13. sequenceFlow from E23 to E28
R14. sequenceFlow from E15 to E16
R15. sequenceFlow from E12 to E10
R16. sequenceFlow from E26 to E23
R17. sequenceFlow from E20 to E17
R18. sequenceFlow from E25 to E27
R19. sequenceFlow from E27 to E26
R20. sequenceFlow from E27 to E33
R21. sequenceFlow from E10 to E17
R22. sequenceFlow from E33 to E28
R23. sequenceFlow from E28 to E31
R24. sequenceFlow from E16 to E12
R25. sequenceFlow from E16 to E20
R26. sequenceFlow from E17 to E18
R27. association from E12 to E7
R28. messageFlow from E2 to E19 "Message Flow 1"
R29. messageFlow from E18 to E4 "Message Flow 2"
