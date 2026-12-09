Draw the following BPMN diagram in BPMN 2.0 XML. It has 99 elements and 87 relationships.
Title: B.2.0

Elements:
E1. participant "Participant"
E2. subProcess "Collapsed Sub-Process 1 Multi-Instances" (inside E1)
E3. task "Task 5" (inside E1)
E4. task "Abstract Task 1" (inside E1)
E5. sendTask "Send Task 2" (inside E1)
E6. userTask "User Task 3" (inside E1)
E7. serviceTask "Service Task 4" (inside E1)
E8. inclusiveGateway "Inclusive Gateway 1" (inside E1)
E9. intermediateThrowEvent with signalEventDefinition "Intermediate Event Signal Throw 1" (inside E1)
E10. startEvent with timerEventDefinition "Start Event 1 Timer" (inside E1)
E11. boundaryEvent with conditionalEventDefinition, cancelActivity=false "Boundary Intermediate Event Non-Interrupting Conditional" (inside E3)
E12. task "Task 6" (inside E1)
E13. parallelGateway "Parallel Gateway 2" (inside E1)
E14. endEvent with messageEventDefinition "End Event 1 Message" (inside E1)
E15. subProcess "Expanded Sub-Process 1" (inside E1)
E16. callActivity "Call Activity calling a Global User Task" (inside E1)
E17. userTask "User Task 7 Standard Loop" (inside E15)
E18. userTask "User Task 8" (inside E1)
E19. startEvent "Start Event 2" (inside E15)
E20. endEvent "End Event 2" (inside E15)
E21. dataObjectReference "Data Object" (inside E1)
E22. boundaryEvent with escalationEventDefinition, cancelActivity=false (no label) (inside E18)
E23. task "Task 9" (inside E1)
E24. task "Task 10" (inside E1)
E25. intermediateCatchEvent with conditionalEventDefinition "Intermediate Event Conditional Catch" (inside E1)
E26. endEvent with signalEventDefinition "End Event 3 Signal" (inside E1)
E27. textAnnotation "Annotation" (inside E1)
E28. participant "Pool"
E29. lane "Lane 1" (inside E28)
E30. callActivity "Expanded Call Activity" (inside E29)
E31. startEvent "Start Event 3"
E32. userTask "User Task 12 Muti-Inst. Seq."
E33. userTask "User Task 13"
E34. serviceTask "Service Task 14"
E35. serviceTask "Service Task 15" (inside E29)
E36. receiveTask "Receive Task 16" (inside E29)
E37. endEvent "End Event 4"
E38. endEvent with messageEventDefinition "End Event 6 Message" (inside E29)
E39. group "Group"
E40. intermediateCatchEvent with timerEventDefinition "Intermediate Event Timer Catch" (inside E29)
E41. boundaryEvent with messageEventDefinition "Boundary Intermediate Event Interrupting Message" (inside E33)
E42. boundaryEvent with conditionalEventDefinition "Boundary Intermediate Event Interrupting Conditional" (inside E35)
E43. startEvent with conditionalEventDefinition "Start Event 4 Conditional"
E44. endEvent with terminateEventDefinition "End Event 5 Terminate"
E45. intermediateThrowEvent with linkEventDefinition "Intermediate Event Link" (inside E29)
E46. callActivity "Collapsed Call Activity" (inside E29)
E47. task "Task 11" (inside E29)
E48. subProcess "Collapsed Sub-Process 2" (inside E29)
E49. task "Task 17" (inside E29)
E50. eventBasedGateway "Event Base Gateway 3" (inside E29)
E51. exclusiveGateway "Exclusive Gateway 4" (inside E29)
E52. intermediateCatchEvent with messageEventDefinition "Intermediate Event Message Catch" (inside E29)
E53. intermediateThrowEvent with messageEventDefinition "Intermediate Event Message Throw" (inside E29)
E54. endEvent "End Event 7 None" (inside E29)
E55. startEvent with messageEventDefinition "Start Event 2 Message" (inside E29)
E56. boundaryEvent with messageEventDefinition, cancelActivity=false "Boundary Intermediate Event Non-Interrupting Message" (inside E49)
E57. boundaryEvent with escalationEventDefinition, cancelActivity=false "Boundary Intermediate Event Non-Interrupting Escalation" (inside E46)
E58. task "Task 19" (inside E29)
E59. dataStoreReference "Data Store Reference" (inside E28)
E60. task "Task 18" (inside E29)
E61. intermediateThrowEvent with escalationEventDefinition (no label) (inside E29)
E62. subProcess "Expanded Sub-Process 2" (inside E29)
E63. serviceTask "Service Task 22" (inside E62)
E64. task "Task 21" (inside E29)
E65. task "Task 23" (inside E29)
E66. endEvent "End Event 8 None" (inside E62)
E67. intermediateCatchEvent with messageEventDefinition "Intermediate Event Message Catch 2" (inside E29)
E68. startEvent "Start Event 5 None" (inside E62)
E69. boundaryEvent with timerEventDefinition "Boundary Intermediate Event Interrupting Timer" (inside E64)
E70. boundaryEvent with signalEventDefinition, cancelActivity=false "Boundary Intermediate Event Non-Interrupting Signal" (inside E65)
E71. boundaryEvent with errorEventDefinition "Boundary Intermediate Event Interrupting Error" (inside E62)
E72. boundaryEvent with timerEventDefinition, cancelActivity=false "Boundary Intermediate Event Non-Interrupting Timer" (inside E62)
E73. task "Task 24" (inside E29)
E74. lane "Lane 2" (inside E28)
E75. task "Task 27" (inside E74)
E76. task "Task 29" (inside E74)
E77. task "Task 30" (inside E74)
E78. endEvent "End Event 10" (inside E74)
E79. task "Task 28" (inside E74)
E80. inclusiveGateway "Inclusive Gateway 6" (inside E74)
E81. task "Task 25" (inside E74)
E82. task "Task 26" (inside E74)
E83. parallelGateway "Parallel Gateway 5" (inside E74)
E84. intermediateThrowEvent with signalEventDefinition "Intermediate Event Signal Throw 2" (inside E74)
E85. startEvent with signalEventDefinition "Start Event 6 Signal" (inside E74)
E86. parallelGateway "Parallel Gateway 7" (inside E74)
E87. endEvent with escalationEventDefinition "End Event 11 Escalation" (inside E74)
E88. subProcess "Expanded Sub-Process 3" (inside E74)
E89. task "Task 31" (inside E88)
E90. exclusiveGateway "Exclusive Gateway 7" (inside E88)
E91. intermediateCatchEvent with signalEventDefinition "Intermediate Event Signal Catch" (inside E88)
E92. endEvent "End Event 12" (inside E88)
E93. startEvent "Start Event 7" (inside E88)
E94. task "Task 32" (inside E74)
E95. intermediateCatchEvent with linkEventDefinition "Intermediate Event Link" (inside E74)
E96. endEvent with errorEventDefinition "End Event 13 Error" (inside E88)
E97. boundaryEvent with signalEventDefinition (no label) (inside E94)
E98. task "Task 33" (inside E74)
E99. endEvent "End Event 14" (inside E74)

Relationships:
R1. sequenceFlow from E31 to E32
R2. sequenceFlow from E32 to E33
R3. sequenceFlow from E34 to E37
R4. sequenceFlow from E41 to E44
R5. sequenceFlow from E43 to E32
R6. sequenceFlow from E33 to E34
R7. dataInputAssociation from E21 to E6
R8. sequenceFlow from E19 to E17
R9. sequenceFlow from E17 to E20
R10. sequenceFlow from E10 to E4
R11. sequenceFlow from E4 to E5
R12. sequenceFlow from E5 to E6
R13. sequenceFlow from E2 to E3
R14. sequenceFlow from E6 to E8
R15. sequenceFlow from E8 to E7 "Conditional Sequence Flow"
R16. sequenceFlow from E8 to E16 "Default Sequence Flow 1"
R17. sequenceFlow from E7 to E9
R18. sequenceFlow from E16 to E15
R19. sequenceFlow from E9 to E2
R20. sequenceFlow from E13 to E14
R21. sequenceFlow from E15 to E18
R22. sequenceFlow from E22 to E23
R23. sequenceFlow from E18 to E13
R24. sequenceFlow from E11 to E12
R25. sequenceFlow from E3 to E13
R26. sequenceFlow from E12 to E13
R27. sequenceFlow from E23 to E25
R28. sequenceFlow from E24 to E26
R29. sequenceFlow from E25 to E24
R30. association from E15 to E27
R31. sequenceFlow from E68 to E63
R32. sequenceFlow from E63 to E66
R33. sequenceFlow from E93 to E91
R34. sequenceFlow from E91 to E89
R35. sequenceFlow from E89 to E90
R36. sequenceFlow from E90 to E92
R37. sequenceFlow from E90 to E96
R38. sequenceFlow from E55 to E47
R39. sequenceFlow from E50 to E67
R40. sequenceFlow from E50 to E40
R41. sequenceFlow from E47 to E50
R42. sequenceFlow from E50 to E52
R43. sequenceFlow from E40 to E30
R44. sequenceFlow from E52 to E48
R45. sequenceFlow from E67 to E64
R46. sequenceFlow from E48 to E51
R47. sequenceFlow from E51 to E53 "Default Sequence Flow 2"
R48. sequenceFlow from E51 to E60
R49. sequenceFlow from E53 to E46
R50. sequenceFlow from E69 to E75
R51. sequenceFlow from E57 to E60
R52. sequenceFlow from E30 to E35
R53. sequenceFlow from E85 to E81
R54. sequenceFlow from E81 to E83
R55. sequenceFlow from E83 to E82
R56. sequenceFlow from E83 to E88
R57. sequenceFlow from E35 to E36
R58. sequenceFlow from E42 to E45
R59. sequenceFlow from E36 to E38
R60. sequenceFlow from E95 to E88
R61. sequenceFlow from E82 to E84
R62. sequenceFlow from E64 to E62
R63. sequenceFlow from E75 to E80
R64. sequenceFlow from E84 to E80
R65. sequenceFlow from E60 to E61
R66. sequenceFlow from E46 to E49
R67. sequenceFlow from E49 to E54
R68. sequenceFlow from E62 to E65
R69. sequenceFlow from E58 to E54
R70. sequenceFlow from E56 to E58
R71. sequenceFlow from E71 to E76
R72. sequenceFlow from E76 to E78
R73. sequenceFlow from E72 to E77
R74. sequenceFlow from E61 to E65
R75. sequenceFlow from E65 to E54
R76. sequenceFlow from E70 to E73
R77. sequenceFlow from E73 to E87
R78. sequenceFlow from E88 to E94
R79. sequenceFlow from E77 to E87
R80. sequenceFlow from E80 to E79
R81. sequenceFlow from E79 to E86
R82. sequenceFlow from E86 to E87
R83. sequenceFlow from E97 to E98
R84. sequenceFlow from E98 to E99
R85. sequenceFlow from E94 to E86
R86. messageFlow from E38 to E24 "Message Flow 2"
R87. messageFlow from E5 to E55 "Message Flow 1"
