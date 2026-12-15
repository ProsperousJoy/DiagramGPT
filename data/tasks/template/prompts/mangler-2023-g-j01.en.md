Draw the following BPMN diagram in BPMN 2.0 XML. It has 53 elements and 68 relationships.
Title: G_j01

Elements:
E1. dataStoreReference "Inventory"
E2. textAnnotation (no label)
E3. textAnnotation "milestone?"
E4. serviceTask "Notify player"
E5. textAnnotation (no label)
E6. userTask "Brag about materials"
E7. serviceTask "Notify player"
E8. scriptTask "Check available ressources"
E9. scriptTask "Check for available tools"
E10. scriptTask "Create Farming List"
E11. scriptTask "Collect Materials"
E12. scriptTask "Check Inventory"
E13. scriptTask "Check Tool List"
E14. userTask "Activate Farming Bot"
E15. exclusiveGateway (no label)
E16. exclusiveGateway "Adjust the List?"
E17. eventBasedGateway (no label)
E18. parallelGateway (no label)
E19. exclusiveGateway (no label)
E20. inclusiveGateway (no label)
E21. inclusiveGateway (no label)
E22. exclusiveGateway (no label)
E23. exclusiveGateway (no label)
E24. exclusiveGateway (no label)
E25. parallelGateway (no label)
E26. exclusiveGateway "satisfied"
E27. intermediateCatchEvent with timerEventDefinition "1 hour"
E28. startEvent "Start Game"
E29. endEvent "Farming Bot finished"
E30. userTask "Send materials to friends"
E31. scriptTask "Create available tools"
E32. textAnnotation (no label)
E33. intermediateCatchEvent with signalEventDefinition "Natural Disaster"
E34. textAnnotation (no label)
E35. textAnnotation (no label)
E36. userTask "Adjust Farming List"
E37. exclusiveGateway (no label)
E38. userTask "Play Game"
E39. textAnnotation (no label)
E40. dataObjectReference "Farming List"
E41. scriptTask "Check Inventory for damages"
E42. userTask "Deactivate Farming Bot"
E43. dataObjectReference "Tool List"
E44. textAnnotation "What does the player want?"
E45. userTask "Quit Game"
E46. endEvent with terminateEventDefinition "Game session ended"
E47. endEvent with terminateEventDefinition "farming bot deactivated"
E48. scriptTask "Check tool list"
E49. dataStoreReference "Inventory"
E50. dataStoreReference "Inventory"
E51. scriptTask "Create available tools"
E52. exclusiveGateway (no label)
E53. exclusiveGateway (no label)

Relationships:
R1. dataInputAssociation from E1 to E8
R2. dataInputAssociation from E1 to E9
R3. dataOutputAssociation from E10 to E40
R4. dataInputAssociation from E40 to E11
R5. dataOutputAssociation from E11 to E1
R6. dataInputAssociation from E1 to E12
R7. dataInputAssociation from E50 to E36
R8. dataOutputAssociation from E36 to E40
R9. dataOutputAssociation from E31 to E49
R10. dataInputAssociation from E50 to E41
R11. dataOutputAssociation from E51 to E49
R12. dataInputAssociation from E43 to E48
R13. dataInputAssociation from E43 to E13
R14. sequenceFlow from E30 to E21
R15. sequenceFlow from E6 to E21
R16. sequenceFlow from E21 to E29
R17. sequenceFlow from E28 to E24
R18. sequenceFlow from E8 to E9
R19. sequenceFlow from E9 to E10
R20. sequenceFlow from E10 to E15
R21. sequenceFlow from E15 to E11
R22. sequenceFlow from E36 to E15
R23. sequenceFlow from E11 to E16
R24. sequenceFlow from E37 to E36
R25. sequenceFlow from E17 to E33
R26. sequenceFlow from E18 to E19
R27. sequenceFlow from E33 to E41
R28. sequenceFlow from E27 to E12
R29. sequenceFlow from E17 to E27
R30. sequenceFlow from E12 to E13
R31. sequenceFlow from E20 to E6 "brag"
R32. sequenceFlow from E16 to E37 "Yes"
R33. sequenceFlow from E16 to E17 "No"
R34. sequenceFlow from E20 to E30 "send"
R35. sequenceFlow from E48 to E53
R36. sequenceFlow from E13 to E22
R37. sequenceFlow from E4 to E19
R38. sequenceFlow from E19 to E26
R39. sequenceFlow from E23 to E4 "all tools are already available"
R40. sequenceFlow from E25 to E31
R41. sequenceFlow from E25 to E7
R42. sequenceFlow from E7 to E18
R43. sequenceFlow from E31 to E18
R44. sequenceFlow from E26 to E20 "satisfied with materials?"
R45. sequenceFlow from E53 to E51 "materials available"
R46. sequenceFlow from E51 to E52
R47. sequenceFlow from E52 to E37
R48. sequenceFlow from E53 to E52 "not enough materials available"
R49. sequenceFlow from E41 to E48
R50. sequenceFlow from E22 to E23 "milestone reached"
R51. sequenceFlow from E26 to E37 "player wants more materials"
R52. sequenceFlow from E42 to E47
R53. sequenceFlow from E22 to E15 "milestone not reached + continue farming"
R54. sequenceFlow from E23 to E25 "New tools are still needed"
R55. sequenceFlow from E22 to E42 "milestone not reached + end farming anyway"
R56. sequenceFlow from E14 to E8
R57. sequenceFlow from E38 to E45
R58. sequenceFlow from E45 to E46
R59. sequenceFlow from E24 to E14 "Use farming Bot"
R60. sequenceFlow from E24 to E38 "Play game regularly"
R61. association from E22 to E3
R62. association from E20 to E44
R63. association from R50 to E2
R64. association from E26 to E32
R65. association from R55 to E39
R66. association from R54 to E35
R67. association from R59 to E5
R68. association from R60 to E34
