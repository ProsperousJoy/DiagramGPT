Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 99 elemen dan 87 hubungan.
Judul: B.2.0

Elemen:
E1. participant "Participant"
E2. subProcess "Collapsed Sub-Process 1 Multi-Instances" (di dalam E1)
E3. task "Task 5" (di dalam E1)
E4. task "Abstract Task 1" (di dalam E1)
E5. sendTask "Send Task 2" (di dalam E1)
E6. userTask "User Task 3" (di dalam E1)
E7. serviceTask "Service Task 4" (di dalam E1)
E8. inclusiveGateway "Inclusive Gateway 1" (di dalam E1)
E9. intermediateThrowEvent dengan signalEventDefinition "Intermediate Event Signal Throw 1" (di dalam E1)
E10. startEvent dengan timerEventDefinition "Start Event 1 Timer" (di dalam E1)
E11. boundaryEvent dengan conditionalEventDefinition, cancelActivity=false "Boundary Intermediate Event Non-Interrupting Conditional" (di dalam E3)
E12. task "Task 6" (di dalam E1)
E13. parallelGateway "Parallel Gateway 2" (di dalam E1)
E14. endEvent dengan messageEventDefinition "End Event 1 Message" (di dalam E1)
E15. subProcess "Expanded Sub-Process 1" (di dalam E1)
E16. callActivity "Call Activity calling a Global User Task" (di dalam E1)
E17. userTask "User Task 7 Standard Loop" (di dalam E15)
E18. userTask "User Task 8" (di dalam E1)
E19. startEvent "Start Event 2" (di dalam E15)
E20. endEvent "End Event 2" (di dalam E15)
E21. dataObjectReference "Data Object" (di dalam E1)
E22. boundaryEvent dengan escalationEventDefinition, cancelActivity=false (tanpa label) (di dalam E18)
E23. task "Task 9" (di dalam E1)
E24. task "Task 10" (di dalam E1)
E25. intermediateCatchEvent dengan conditionalEventDefinition "Intermediate Event Conditional Catch" (di dalam E1)
E26. endEvent dengan signalEventDefinition "End Event 3 Signal" (di dalam E1)
E27. textAnnotation "Annotation" (di dalam E1)
E28. participant "Pool"
E29. lane "Lane 1" (di dalam E28)
E30. callActivity "Expanded Call Activity" (di dalam E29)
E31. startEvent "Start Event 3"
E32. userTask "User Task 12 Muti-Inst. Seq."
E33. userTask "User Task 13"
E34. serviceTask "Service Task 14"
E35. serviceTask "Service Task 15" (di dalam E29)
E36. receiveTask "Receive Task 16" (di dalam E29)
E37. endEvent "End Event 4"
E38. endEvent dengan messageEventDefinition "End Event 6 Message" (di dalam E29)
E39. group "Group"
E40. intermediateCatchEvent dengan timerEventDefinition "Intermediate Event Timer Catch" (di dalam E29)
E41. boundaryEvent dengan messageEventDefinition "Boundary Intermediate Event Interrupting Message" (di dalam E33)
E42. boundaryEvent dengan conditionalEventDefinition "Boundary Intermediate Event Interrupting Conditional" (di dalam E35)
E43. startEvent dengan conditionalEventDefinition "Start Event 4 Conditional"
E44. endEvent dengan terminateEventDefinition "End Event 5 Terminate"
E45. intermediateThrowEvent dengan linkEventDefinition "Intermediate Event Link" (di dalam E29)
E46. callActivity "Collapsed Call Activity" (di dalam E29)
E47. task "Task 11" (di dalam E29)
E48. subProcess "Collapsed Sub-Process 2" (di dalam E29)
E49. task "Task 17" (di dalam E29)
E50. eventBasedGateway "Event Base Gateway 3" (di dalam E29)
E51. exclusiveGateway "Exclusive Gateway 4" (di dalam E29)
E52. intermediateCatchEvent dengan messageEventDefinition "Intermediate Event Message Catch" (di dalam E29)
E53. intermediateThrowEvent dengan messageEventDefinition "Intermediate Event Message Throw" (di dalam E29)
E54. endEvent "End Event 7 None" (di dalam E29)
E55. startEvent dengan messageEventDefinition "Start Event 2 Message" (di dalam E29)
E56. boundaryEvent dengan messageEventDefinition, cancelActivity=false "Boundary Intermediate Event Non-Interrupting Message" (di dalam E49)
E57. boundaryEvent dengan escalationEventDefinition, cancelActivity=false "Boundary Intermediate Event Non-Interrupting Escalation" (di dalam E46)
E58. task "Task 19" (di dalam E29)
E59. dataStoreReference "Data Store Reference" (di dalam E28)
E60. task "Task 18" (di dalam E29)
E61. intermediateThrowEvent dengan escalationEventDefinition (tanpa label) (di dalam E29)
E62. subProcess "Expanded Sub-Process 2" (di dalam E29)
E63. serviceTask "Service Task 22" (di dalam E62)
E64. task "Task 21" (di dalam E29)
E65. task "Task 23" (di dalam E29)
E66. endEvent "End Event 8 None" (di dalam E62)
E67. intermediateCatchEvent dengan messageEventDefinition "Intermediate Event Message Catch 2" (di dalam E29)
E68. startEvent "Start Event 5 None" (di dalam E62)
E69. boundaryEvent dengan timerEventDefinition "Boundary Intermediate Event Interrupting Timer" (di dalam E64)
E70. boundaryEvent dengan signalEventDefinition, cancelActivity=false "Boundary Intermediate Event Non-Interrupting Signal" (di dalam E65)
E71. boundaryEvent dengan errorEventDefinition "Boundary Intermediate Event Interrupting Error" (di dalam E62)
E72. boundaryEvent dengan timerEventDefinition, cancelActivity=false "Boundary Intermediate Event Non-Interrupting Timer" (di dalam E62)
E73. task "Task 24" (di dalam E29)
E74. lane "Lane 2" (di dalam E28)
E75. task "Task 27" (di dalam E74)
E76. task "Task 29" (di dalam E74)
E77. task "Task 30" (di dalam E74)
E78. endEvent "End Event 10" (di dalam E74)
E79. task "Task 28" (di dalam E74)
E80. inclusiveGateway "Inclusive Gateway 6" (di dalam E74)
E81. task "Task 25" (di dalam E74)
E82. task "Task 26" (di dalam E74)
E83. parallelGateway "Parallel Gateway 5" (di dalam E74)
E84. intermediateThrowEvent dengan signalEventDefinition "Intermediate Event Signal Throw 2" (di dalam E74)
E85. startEvent dengan signalEventDefinition "Start Event 6 Signal" (di dalam E74)
E86. parallelGateway "Parallel Gateway 7" (di dalam E74)
E87. endEvent dengan escalationEventDefinition "End Event 11 Escalation" (di dalam E74)
E88. subProcess "Expanded Sub-Process 3" (di dalam E74)
E89. task "Task 31" (di dalam E88)
E90. exclusiveGateway "Exclusive Gateway 7" (di dalam E88)
E91. intermediateCatchEvent dengan signalEventDefinition "Intermediate Event Signal Catch" (di dalam E88)
E92. endEvent "End Event 12" (di dalam E88)
E93. startEvent "Start Event 7" (di dalam E88)
E94. task "Task 32" (di dalam E74)
E95. intermediateCatchEvent dengan linkEventDefinition "Intermediate Event Link" (di dalam E74)
E96. endEvent dengan errorEventDefinition "End Event 13 Error" (di dalam E88)
E97. boundaryEvent dengan signalEventDefinition (tanpa label) (di dalam E94)
E98. task "Task 33" (di dalam E74)
E99. endEvent "End Event 14" (di dalam E74)

Hubungan:
R1. sequenceFlow dari E31 ke E32
R2. sequenceFlow dari E32 ke E33
R3. sequenceFlow dari E34 ke E37
R4. sequenceFlow dari E41 ke E44
R5. sequenceFlow dari E43 ke E32
R6. sequenceFlow dari E33 ke E34
R7. dataInputAssociation dari E21 ke E6
R8. sequenceFlow dari E19 ke E17
R9. sequenceFlow dari E17 ke E20
R10. sequenceFlow dari E10 ke E4
R11. sequenceFlow dari E4 ke E5
R12. sequenceFlow dari E5 ke E6
R13. sequenceFlow dari E2 ke E3
R14. sequenceFlow dari E6 ke E8
R15. sequenceFlow dari E8 ke E7 "Conditional Sequence Flow"
R16. sequenceFlow dari E8 ke E16 "Default Sequence Flow 1"
R17. sequenceFlow dari E7 ke E9
R18. sequenceFlow dari E16 ke E15
R19. sequenceFlow dari E9 ke E2
R20. sequenceFlow dari E13 ke E14
R21. sequenceFlow dari E15 ke E18
R22. sequenceFlow dari E22 ke E23
R23. sequenceFlow dari E18 ke E13
R24. sequenceFlow dari E11 ke E12
R25. sequenceFlow dari E3 ke E13
R26. sequenceFlow dari E12 ke E13
R27. sequenceFlow dari E23 ke E25
R28. sequenceFlow dari E24 ke E26
R29. sequenceFlow dari E25 ke E24
R30. association dari E15 ke E27
R31. sequenceFlow dari E68 ke E63
R32. sequenceFlow dari E63 ke E66
R33. sequenceFlow dari E93 ke E91
R34. sequenceFlow dari E91 ke E89
R35. sequenceFlow dari E89 ke E90
R36. sequenceFlow dari E90 ke E92
R37. sequenceFlow dari E90 ke E96
R38. sequenceFlow dari E55 ke E47
R39. sequenceFlow dari E50 ke E67
R40. sequenceFlow dari E50 ke E40
R41. sequenceFlow dari E47 ke E50
R42. sequenceFlow dari E50 ke E52
R43. sequenceFlow dari E40 ke E30
R44. sequenceFlow dari E52 ke E48
R45. sequenceFlow dari E67 ke E64
R46. sequenceFlow dari E48 ke E51
R47. sequenceFlow dari E51 ke E53 "Default Sequence Flow 2"
R48. sequenceFlow dari E51 ke E60
R49. sequenceFlow dari E53 ke E46
R50. sequenceFlow dari E69 ke E75
R51. sequenceFlow dari E57 ke E60
R52. sequenceFlow dari E30 ke E35
R53. sequenceFlow dari E85 ke E81
R54. sequenceFlow dari E81 ke E83
R55. sequenceFlow dari E83 ke E82
R56. sequenceFlow dari E83 ke E88
R57. sequenceFlow dari E35 ke E36
R58. sequenceFlow dari E42 ke E45
R59. sequenceFlow dari E36 ke E38
R60. sequenceFlow dari E95 ke E88
R61. sequenceFlow dari E82 ke E84
R62. sequenceFlow dari E64 ke E62
R63. sequenceFlow dari E75 ke E80
R64. sequenceFlow dari E84 ke E80
R65. sequenceFlow dari E60 ke E61
R66. sequenceFlow dari E46 ke E49
R67. sequenceFlow dari E49 ke E54
R68. sequenceFlow dari E62 ke E65
R69. sequenceFlow dari E58 ke E54
R70. sequenceFlow dari E56 ke E58
R71. sequenceFlow dari E71 ke E76
R72. sequenceFlow dari E76 ke E78
R73. sequenceFlow dari E72 ke E77
R74. sequenceFlow dari E61 ke E65
R75. sequenceFlow dari E65 ke E54
R76. sequenceFlow dari E70 ke E73
R77. sequenceFlow dari E73 ke E87
R78. sequenceFlow dari E88 ke E94
R79. sequenceFlow dari E77 ke E87
R80. sequenceFlow dari E80 ke E79
R81. sequenceFlow dari E79 ke E86
R82. sequenceFlow dari E86 ke E87
R83. sequenceFlow dari E97 ke E98
R84. sequenceFlow dari E98 ke E99
R85. sequenceFlow dari E94 ke E86
R86. messageFlow dari E38 ke E24 "Message Flow 2"
R87. messageFlow dari E5 ke E55 "Message Flow 1"
