Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 53 elemen dan 68 hubungan.
Judul: G_j01

Elemen:
E1. dataStoreReference "Inventory"
E2. textAnnotation (tanpa label)
E3. textAnnotation "milestone?"
E4. serviceTask "Notify player"
E5. textAnnotation (tanpa label)
E6. userTask "Brag about materials"
E7. serviceTask "Notify player"
E8. scriptTask "Check available ressources"
E9. scriptTask "Check for available tools"
E10. scriptTask "Create Farming List"
E11. scriptTask "Collect Materials"
E12. scriptTask "Check Inventory"
E13. scriptTask "Check Tool List"
E14. userTask "Activate Farming Bot"
E15. exclusiveGateway (tanpa label)
E16. exclusiveGateway "Adjust the List?"
E17. eventBasedGateway (tanpa label)
E18. parallelGateway (tanpa label)
E19. exclusiveGateway (tanpa label)
E20. inclusiveGateway (tanpa label)
E21. inclusiveGateway (tanpa label)
E22. exclusiveGateway (tanpa label)
E23. exclusiveGateway (tanpa label)
E24. exclusiveGateway (tanpa label)
E25. parallelGateway (tanpa label)
E26. exclusiveGateway "satisfied"
E27. intermediateCatchEvent dengan timerEventDefinition "1 hour"
E28. startEvent "Start Game"
E29. endEvent "Farming Bot finished"
E30. userTask "Send materials to friends"
E31. scriptTask "Create available tools"
E32. textAnnotation (tanpa label)
E33. intermediateCatchEvent dengan signalEventDefinition "Natural Disaster"
E34. textAnnotation (tanpa label)
E35. textAnnotation (tanpa label)
E36. userTask "Adjust Farming List"
E37. exclusiveGateway (tanpa label)
E38. userTask "Play Game"
E39. textAnnotation (tanpa label)
E40. dataObjectReference "Farming List"
E41. scriptTask "Check Inventory for damages"
E42. userTask "Deactivate Farming Bot"
E43. dataObjectReference "Tool List"
E44. textAnnotation "What does the player want?"
E45. userTask "Quit Game"
E46. endEvent dengan terminateEventDefinition "Game session ended"
E47. endEvent dengan terminateEventDefinition "farming bot deactivated"
E48. scriptTask "Check tool list"
E49. dataStoreReference "Inventory"
E50. dataStoreReference "Inventory"
E51. scriptTask "Create available tools"
E52. exclusiveGateway (tanpa label)
E53. exclusiveGateway (tanpa label)

Hubungan:
R1. dataInputAssociation dari E1 ke E8
R2. dataInputAssociation dari E1 ke E9
R3. dataOutputAssociation dari E10 ke E40
R4. dataInputAssociation dari E40 ke E11
R5. dataOutputAssociation dari E11 ke E1
R6. dataInputAssociation dari E1 ke E12
R7. dataInputAssociation dari E50 ke E36
R8. dataOutputAssociation dari E36 ke E40
R9. dataOutputAssociation dari E31 ke E49
R10. dataInputAssociation dari E50 ke E41
R11. dataOutputAssociation dari E51 ke E49
R12. dataInputAssociation dari E43 ke E48
R13. dataInputAssociation dari E43 ke E13
R14. sequenceFlow dari E30 ke E21
R15. sequenceFlow dari E6 ke E21
R16. sequenceFlow dari E21 ke E29
R17. sequenceFlow dari E28 ke E24
R18. sequenceFlow dari E8 ke E9
R19. sequenceFlow dari E9 ke E10
R20. sequenceFlow dari E10 ke E15
R21. sequenceFlow dari E15 ke E11
R22. sequenceFlow dari E36 ke E15
R23. sequenceFlow dari E11 ke E16
R24. sequenceFlow dari E37 ke E36
R25. sequenceFlow dari E17 ke E33
R26. sequenceFlow dari E18 ke E19
R27. sequenceFlow dari E33 ke E41
R28. sequenceFlow dari E27 ke E12
R29. sequenceFlow dari E17 ke E27
R30. sequenceFlow dari E12 ke E13
R31. sequenceFlow dari E20 ke E6 "brag"
R32. sequenceFlow dari E16 ke E37 "Yes"
R33. sequenceFlow dari E16 ke E17 "No"
R34. sequenceFlow dari E20 ke E30 "send"
R35. sequenceFlow dari E48 ke E53
R36. sequenceFlow dari E13 ke E22
R37. sequenceFlow dari E4 ke E19
R38. sequenceFlow dari E19 ke E26
R39. sequenceFlow dari E23 ke E4 "all tools are already available"
R40. sequenceFlow dari E25 ke E31
R41. sequenceFlow dari E25 ke E7
R42. sequenceFlow dari E7 ke E18
R43. sequenceFlow dari E31 ke E18
R44. sequenceFlow dari E26 ke E20 "satisfied with materials?"
R45. sequenceFlow dari E53 ke E51 "materials available"
R46. sequenceFlow dari E51 ke E52
R47. sequenceFlow dari E52 ke E37
R48. sequenceFlow dari E53 ke E52 "not enough materials available"
R49. sequenceFlow dari E41 ke E48
R50. sequenceFlow dari E22 ke E23 "milestone reached"
R51. sequenceFlow dari E26 ke E37 "player wants more materials"
R52. sequenceFlow dari E42 ke E47
R53. sequenceFlow dari E22 ke E15 "milestone not reached + continue farming"
R54. sequenceFlow dari E23 ke E25 "New tools are still needed"
R55. sequenceFlow dari E22 ke E42 "milestone not reached + end farming anyway"
R56. sequenceFlow dari E14 ke E8
R57. sequenceFlow dari E38 ke E45
R58. sequenceFlow dari E45 ke E46
R59. sequenceFlow dari E24 ke E14 "Use farming Bot"
R60. sequenceFlow dari E24 ke E38 "Play game regularly"
R61. association dari E22 ke E3
R62. association dari E20 ke E44
R63. association dari R50 ke E2
R64. association dari E26 ke E32
R65. association dari R55 ke E39
R66. association dari R54 ke E35
R67. association dari R59 ke E5
R68. association dari R60 ke E34
