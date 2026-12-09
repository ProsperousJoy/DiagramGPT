Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 68 elemen dan 96 hubungan.
Judul: Email Voting 2

Elemen:
E1. subProcess "Collect Votes"
E2. intermediateCatchEvent dengan timerEventDefinition "Wait until Monday, 9 Am" (di dalam E1)
E3. subProcess "Discussion Cycle"
E4. userTask "Check Calendar for Conference Call" (di dalam E1)
E5. textAnnotation "The Process will loop if there is no discussion of the issues or sufficient solutions" (di dalam E3)
E6. exclusiveGateway "Conference Call in Voting Week?" (di dalam E1)
E7. userTask "Moderate E-mail Discussion" (di dalam E3)
E8. boundaryEvent dengan timerEventDefinition "7 Days" (di dalam E7)
E9. userTask "Moderate Conference Call Discussion" (di dalam E1)
E10. dataObjectReference "Warning Text" (di dalam E3)
E11. intermediateCatchEvent dengan timerEventDefinition "Wait until Thursday, 9am" (di dalam E1)
E12. dataObjectReference "Issue List" (di dalam E1)
E13. dataInput "Issue List [Initial]"
E14. dataObjectReference "Issue List" (di dalam E3)
E15. subProcess (tanpa label)
E16. userTask "Moderate E-mail Discussion" (di dalam E1)
E17. sendTask "Announce Issues for Discussion" (di dalam E3)
E18. sendTask "E-mail discussion Deadline Warning" (di dalam E3)
E19. task "Evaluate Discussion Progress" (di dalam E3)
E20. userTask "Reduce to Two Solutions" (di dalam E15)
E21. boundaryEvent dengan timerEventDefinition "14 Days" (di dalam E16)
E22. parallelGateway (tanpa label) (di dalam E3)
E23. endEvent (tanpa label) (di dalam E1)
E24. intermediateCatchEvent dengan timerEventDefinition "Delay 6 days from Announcement" (di dalam E3)
E25. userTask "Review Issue List"
E26. sendTask "Announce Issues for Vote"
E27. dataObjectReference "Warning Text" (di dalam E1)
E28. exclusiveGateway "Are issues ready?"
E29. startEvent dengan timerEventDefinition "Friday"
E30. startEvent (tanpa label) (di dalam E1)
E31. dataObjectReference "Issue Votes" (di dalam E15)
E32. sendTask "E-mail Vote Deadline Warning" (di dalam E1)
E33. intermediateCatchEvent dengan timerEventDefinition "Delay 13 days" (di dalam E1)
E34. intermediateCatchEvent dengan timerEventDefinition "Delay 1 day" (di dalam E1)
E35. userTask "Check Calendar for Conference Call" (di dalam E3)
E36. endEvent (tanpa label)
E37. dataObjectReference "Issue List" (di dalam E3)
E38. exclusiveGateway "Conference Call in Discussion Week?" (di dalam E3)
E39. exclusiveGateway (tanpa label) (di dalam E3)
E40. sendTask "E-mail Voters that have to Change Votes" (di dalam E15)
E41. dataObjectReference "Issue Votes"
E42. subProcess (tanpa label) (di dalam E1)
E43. userTask "Increment Tally" (di dalam E42)
E44. userTask "Post Status on Web Site" (di dalam E42)
E45. userTask "Moderate Conference Call Discussion" (di dalam E3)
E46. textAnnotation "Conference Calls are every two weeks" (di dalam E3)
E47. endEvent (tanpa label) (di dalam E42)
E48. startEvent dengan messageEventDefinition, isInterrupting=false "Receive Vote" (di dalam E42)
E49. intermediateCatchEvent dengan timerEventDefinition "Wait until Thursday, 9 am" (di dalam E3)
E50. dataObjectReference "Issue Votes"
E51. exclusiveGateway "2nd Time"
E52. dataObjectReference "Issue List" (di dalam E3)
E53. dataObjectReference "Member Vote" (di dalam E42)
E54. dataObjectReference "Issue Votes" (di dalam E42)
E55. exclusiveGateway "Issues w/o Majority?"
E56. endEvent (tanpa label)
E57. userTask "Post Results on Web Site"
E58. dataObjectReference "Issue Votes"
E59. userTask "Prepare Results"
E60. parallelGateway (tanpa label)
E61. exclusiveGateway "Did Enough Members Vote?"
E62. sendTask "E-mail Results of Vote"
E63. exclusiveGateway "Have the Members been warned?"
E64. userTask "Reduce number of Voting Members and Recalculate Vote"
E65. sendTask "Re-announce Vote with Warning to Voting Members"
E66. dataObjectReference "Issue Votes"
E67. dataObjectReference "Warning Text"
E68. participant "Voting Members"

Hubungan:
R1. dataInputAssociation dari E13 ke E25
R2. dataInputAssociation dari E52 ke E17
R3. dataInputAssociation dari E13 ke E17
R4. dataInputAssociation dari E50 ke E17
R5. dataOutputAssociation dari E17 ke E14
R6. dataInputAssociation dari E14 ke E45
R7. dataInputAssociation dari E10 ke E18
R8. dataInputAssociation dari E14 ke E18
R9. dataInputAssociation dari E14 ke E19
R10. dataOutputAssociation dari E19 ke E52
R11. dataOutputAssociation dari E19 ke E37
R12. sequenceFlow dari E17 ke E7
R13. sequenceFlow dari E17 ke E35
R14. sequenceFlow dari E17 ke E24
R15. sequenceFlow dari E24 ke E18
R16. sequenceFlow dari E18 ke E22
R17. sequenceFlow dari E22 ke E19
R18. sequenceFlow dari E35 ke E38
R19. sequenceFlow dari E38 ke E39 "No"
R20. sequenceFlow dari E38 ke E49 "Yes"
R21. sequenceFlow dari E49 ke E45
R22. sequenceFlow dari E8 ke E22
R23. sequenceFlow dari E45 ke E39
R24. sequenceFlow dari E39 ke E22
R25. association dari E5 ke E19
R26. association dari E46 ke E38
R27. dataInputAssociation dari E41 ke E26
R28. dataInputAssociation dari E37 ke E26
R29. dataOutputAssociation dari E26 ke E12
R30. dataOutputAssociation dari E48 ke E53
R31. dataInputAssociation dari E53 ke E43
R32. dataInputAssociation dari E12 ke E43
R33. dataOutputAssociation dari E43 ke E54
R34. dataInputAssociation dari E54 ke E44
R35. sequenceFlow dari E48 ke E43
R36. sequenceFlow dari E43 ke E44
R37. sequenceFlow dari E44 ke E47
R38. dataInputAssociation dari E12 ke E16
R39. dataInputAssociation dari E12 ke E9
R40. dataInputAssociation dari E27 ke E32
R41. dataInputAssociation dari E12 ke E32
R42. sequenceFlow dari E30 ke E4
R43. sequenceFlow dari E30 ke E16
R44. sequenceFlow dari E30 ke E33
R45. sequenceFlow dari E4 ke E6
R46. sequenceFlow dari E6 ke E2 "No"
R47. sequenceFlow dari E6 ke E11 "Yes"
R48. sequenceFlow dari E11 ke E9
R49. sequenceFlow dari E9 ke E23
R50. sequenceFlow dari E21 ke E23
R51. sequenceFlow dari E33 ke E32
R52. sequenceFlow dari E32 ke E34
R53. sequenceFlow dari E34 ke E23
R54. sequenceFlow dari E2 ke E4
R55. dataInputAssociation dari E54 ke E59
R56. dataOutputAssociation dari E59 ke E66
R57. dataInputAssociation dari E66 ke E57
R58. dataInputAssociation dari E66 ke E62
R59. dataInputAssociation dari E66 ke E64
R60. dataOutputAssociation dari E64 ke E58
R61. dataInputAssociation dari E67 ke E65
R62. dataInputAssociation dari E66 ke E65
R63. dataInputAssociation dari E58 ke E20
R64. dataOutputAssociation dari E20 ke E31
R65. dataInputAssociation dari E31 ke E40
R66. sequenceFlow dari E29 ke E25
R67. sequenceFlow dari E25 ke E28
R68. sequenceFlow dari E28 ke E36 "No"
R69. sequenceFlow dari E28 ke E3 "Yes"
R70. sequenceFlow dari E3 ke E26
R71. sequenceFlow dari E59 ke E57
R72. sequenceFlow dari E59 ke E62
R73. sequenceFlow dari E57 ke E60
R74. sequenceFlow dari E62 ke E60
R75. sequenceFlow dari E60 ke E61
R76. sequenceFlow dari E1 ke E59
R77. sequenceFlow dari E26 ke E1
R78. sequenceFlow dari E61 ke E63 "No"
R79. sequenceFlow dari E61 ke E55 "Yes"
R80. sequenceFlow dari E63 ke E64 "Yes"
R81. sequenceFlow dari E63 ke E65 "No"
R82. sequenceFlow dari E65 ke E1
R83. sequenceFlow dari E64 ke E55
R84. sequenceFlow dari E55 ke E56 "No"
R85. sequenceFlow dari E55 ke E51 "Yes"
R86. sequenceFlow dari E51 ke E15 "No"
R87. sequenceFlow dari E15 ke E26
R88. sequenceFlow dari E51 ke E3 "Yes"
R89. messageFlow dari E17 ke E68 "Issue Announcement"
R90. messageFlow dari E18 ke E68 "Deadline Warning"
R91. messageFlow dari E26 ke E68 "Vote Announcement"
R92. messageFlow dari E68 ke E48 "Vote"
R93. messageFlow dari E32 ke E68 "Deadline Warning"
R94. messageFlow dari E62 ke E68 "Vote Results"
R95. messageFlow dari E65 ke E68 "Vote announcement with Warning"
R96. messageFlow dari E40 ke E68 "Change Vote Message"
