Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 34 elemen dan 29 hubungan.
Judul: B.1.0

Elemen:
E1. participant "Participant"
E2. task "Abstract Task 1" (di dalam E1)
E3. userTask "User Task 2" (di dalam E1)
E4. serviceTask "Service Task 3" (di dalam E1)
E5. endEvent "End Event None 1" (di dalam E1)
E6. startEvent dengan timerEventDefinition "Start Event Timer" (di dalam E1)
E7. textAnnotation "Text Annotation" (di dalam E8)
E8. participant "Pool"
E9. lane "Lane 1" (di dalam E8)
E10. callActivity "Call Activity - Expanded" (di dalam E9)
E11. task "Abstract Task 4"
E12. callActivity "Call Activity Collapsed" (di dalam E9)
E13. endEvent "End Event None 2"
E14. startEvent "Start Event None 1"
E15. parallelGateway "Parallel Gateway Divergence" (di dalam E9)
E16. exclusiveGateway "Exclusive Gateway Divergence 1" (di dalam E9)
E17. exclusiveGateway "Exclusive Gateway Convergence 1" (di dalam E9)
E18. endEvent dengan messageEventDefinition "End Event Message" (di dalam E9)
E19. startEvent dengan messageEventDefinition "Start Event Message" (di dalam E9)
E20. callActivity "Call Activity Calling a Global Task" (di dalam E9)
E21. lane "Lane 2" (di dalam E8)
E22. group "Group"
E23. subProcess "Sub Process - Expanded" (di dalam E21)
E24. task "Abstract Task 6" (di dalam E23)
E25. userTask "User Task 5" (di dalam E21)
E26. subProcess "Collapsed Sub-Process" (di dalam E21)
E27. exclusiveGateway "Exclusive Gateway Divergence 2" (di dalam E21)
E28. exclusiveGateway "Exclusive Gateway Convergence 2" (di dalam E21)
E29. endEvent "End Event None 3" (di dalam E23)
E30. startEvent "Start Event None 2" (di dalam E23)
E31. endEvent dengan terminateEventDefinition "End Event Terminate" (di dalam E21)
E32. dataObjectReference "Data Object" (di dalam E8)
E33. serviceTask "Service Task 7" (di dalam E21)
E34. dataStoreReference "Data Store Reference" (di dalam E8)

Hubungan:
R1. sequenceFlow dari E14 ke E11
R2. sequenceFlow dari E11 ke E13
R3. sequenceFlow dari E6 ke E2
R4. sequenceFlow dari E2 ke E3
R5. sequenceFlow dari E3 ke E4
R6. sequenceFlow dari E4 ke E5
R7. sequenceFlow dari E30 ke E24
R8. sequenceFlow dari E24 ke E29
R9. dataInputAssociation dari E32 ke E33
R10. dataOutputAssociation dari E33 ke E34
R11. sequenceFlow dari E19 ke E15
R12. sequenceFlow dari E15 ke E25
R13. sequenceFlow dari E23 ke E28
R14. sequenceFlow dari E15 ke E16
R15. sequenceFlow dari E12 ke E10
R16. sequenceFlow dari E26 ke E23
R17. sequenceFlow dari E20 ke E17
R18. sequenceFlow dari E25 ke E27
R19. sequenceFlow dari E27 ke E26
R20. sequenceFlow dari E27 ke E33
R21. sequenceFlow dari E10 ke E17
R22. sequenceFlow dari E33 ke E28
R23. sequenceFlow dari E28 ke E31
R24. sequenceFlow dari E16 ke E12
R25. sequenceFlow dari E16 ke E20
R26. sequenceFlow dari E17 ke E18
R27. association dari E12 ke E7
R28. messageFlow dari E2 ke E19 "Message Flow 1"
R29. messageFlow dari E18 ke E4 "Message Flow 2"
