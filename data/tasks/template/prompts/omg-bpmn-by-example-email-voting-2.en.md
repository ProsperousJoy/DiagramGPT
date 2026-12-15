Draw the following BPMN diagram in BPMN 2.0 XML. It has 68 elements and 96 relationships.
Title: Email Voting 2

Elements:
E1. subProcess "Collect Votes"
E2. intermediateCatchEvent with timerEventDefinition "Wait until Monday, 9 Am" (inside E1)
E3. subProcess "Discussion Cycle"
E4. userTask "Check Calendar for Conference Call" (inside E1)
E5. textAnnotation "The Process will loop if there is no discussion of the issues or sufficient solutions" (inside E3)
E6. exclusiveGateway "Conference Call in Voting Week?" (inside E1)
E7. userTask "Moderate E-mail Discussion" (inside E3)
E8. boundaryEvent with timerEventDefinition "7 Days" (inside E7)
E9. userTask "Moderate Conference Call Discussion" (inside E1)
E10. dataObjectReference "Warning Text" (inside E3)
E11. intermediateCatchEvent with timerEventDefinition "Wait until Thursday, 9am" (inside E1)
E12. dataObjectReference "Issue List" (inside E1)
E13. dataInput "Issue List [Initial]"
E14. dataObjectReference "Issue List" (inside E3)
E15. subProcess (no label)
E16. userTask "Moderate E-mail Discussion" (inside E1)
E17. sendTask "Announce Issues for Discussion" (inside E3)
E18. sendTask "E-mail discussion Deadline Warning" (inside E3)
E19. task "Evaluate Discussion Progress" (inside E3)
E20. userTask "Reduce to Two Solutions" (inside E15)
E21. boundaryEvent with timerEventDefinition "14 Days" (inside E16)
E22. parallelGateway (no label) (inside E3)
E23. endEvent (no label) (inside E1)
E24. intermediateCatchEvent with timerEventDefinition "Delay 6 days from Announcement" (inside E3)
E25. userTask "Review Issue List"
E26. sendTask "Announce Issues for Vote"
E27. dataObjectReference "Warning Text" (inside E1)
E28. exclusiveGateway "Are issues ready?"
E29. startEvent with timerEventDefinition "Friday"
E30. startEvent (no label) (inside E1)
E31. dataObjectReference "Issue Votes" (inside E15)
E32. sendTask "E-mail Vote Deadline Warning" (inside E1)
E33. intermediateCatchEvent with timerEventDefinition "Delay 13 days" (inside E1)
E34. intermediateCatchEvent with timerEventDefinition "Delay 1 day" (inside E1)
E35. userTask "Check Calendar for Conference Call" (inside E3)
E36. endEvent (no label)
E37. dataObjectReference "Issue List" (inside E3)
E38. exclusiveGateway "Conference Call in Discussion Week?" (inside E3)
E39. exclusiveGateway (no label) (inside E3)
E40. sendTask "E-mail Voters that have to Change Votes" (inside E15)
E41. dataObjectReference "Issue Votes"
E42. subProcess (no label) (inside E1)
E43. userTask "Increment Tally" (inside E42)
E44. userTask "Post Status on Web Site" (inside E42)
E45. userTask "Moderate Conference Call Discussion" (inside E3)
E46. textAnnotation "Conference Calls are every two weeks" (inside E3)
E47. endEvent (no label) (inside E42)
E48. startEvent with messageEventDefinition, isInterrupting=false "Receive Vote" (inside E42)
E49. intermediateCatchEvent with timerEventDefinition "Wait until Thursday, 9 am" (inside E3)
E50. dataObjectReference "Issue Votes"
E51. exclusiveGateway "2nd Time"
E52. dataObjectReference "Issue List" (inside E3)
E53. dataObjectReference "Member Vote" (inside E42)
E54. dataObjectReference "Issue Votes" (inside E42)
E55. exclusiveGateway "Issues w/o Majority?"
E56. endEvent (no label)
E57. userTask "Post Results on Web Site"
E58. dataObjectReference "Issue Votes"
E59. userTask "Prepare Results"
E60. parallelGateway (no label)
E61. exclusiveGateway "Did Enough Members Vote?"
E62. sendTask "E-mail Results of Vote"
E63. exclusiveGateway "Have the Members been warned?"
E64. userTask "Reduce number of Voting Members and Recalculate Vote"
E65. sendTask "Re-announce Vote with Warning to Voting Members"
E66. dataObjectReference "Issue Votes"
E67. dataObjectReference "Warning Text"
E68. participant "Voting Members"

Relationships:
R1. dataInputAssociation from E13 to E25
R2. dataInputAssociation from E52 to E17
R3. dataInputAssociation from E13 to E17
R4. dataInputAssociation from E50 to E17
R5. dataOutputAssociation from E17 to E14
R6. dataInputAssociation from E14 to E45
R7. dataInputAssociation from E10 to E18
R8. dataInputAssociation from E14 to E18
R9. dataInputAssociation from E14 to E19
R10. dataOutputAssociation from E19 to E52
R11. dataOutputAssociation from E19 to E37
R12. sequenceFlow from E17 to E7
R13. sequenceFlow from E17 to E35
R14. sequenceFlow from E17 to E24
R15. sequenceFlow from E24 to E18
R16. sequenceFlow from E18 to E22
R17. sequenceFlow from E22 to E19
R18. sequenceFlow from E35 to E38
R19. sequenceFlow from E38 to E39 "No"
R20. sequenceFlow from E38 to E49 "Yes"
R21. sequenceFlow from E49 to E45
R22. sequenceFlow from E8 to E22
R23. sequenceFlow from E45 to E39
R24. sequenceFlow from E39 to E22
R25. association from E5 to E19
R26. association from E46 to E38
R27. dataInputAssociation from E41 to E26
R28. dataInputAssociation from E37 to E26
R29. dataOutputAssociation from E26 to E12
R30. dataOutputAssociation from E48 to E53
R31. dataInputAssociation from E53 to E43
R32. dataInputAssociation from E12 to E43
R33. dataOutputAssociation from E43 to E54
R34. dataInputAssociation from E54 to E44
R35. sequenceFlow from E48 to E43
R36. sequenceFlow from E43 to E44
R37. sequenceFlow from E44 to E47
R38. dataInputAssociation from E12 to E16
R39. dataInputAssociation from E12 to E9
R40. dataInputAssociation from E27 to E32
R41. dataInputAssociation from E12 to E32
R42. sequenceFlow from E30 to E4
R43. sequenceFlow from E30 to E16
R44. sequenceFlow from E30 to E33
R45. sequenceFlow from E4 to E6
R46. sequenceFlow from E6 to E2 "No"
R47. sequenceFlow from E6 to E11 "Yes"
R48. sequenceFlow from E11 to E9
R49. sequenceFlow from E9 to E23
R50. sequenceFlow from E21 to E23
R51. sequenceFlow from E33 to E32
R52. sequenceFlow from E32 to E34
R53. sequenceFlow from E34 to E23
R54. sequenceFlow from E2 to E4
R55. dataInputAssociation from E54 to E59
R56. dataOutputAssociation from E59 to E66
R57. dataInputAssociation from E66 to E57
R58. dataInputAssociation from E66 to E62
R59. dataInputAssociation from E66 to E64
R60. dataOutputAssociation from E64 to E58
R61. dataInputAssociation from E67 to E65
R62. dataInputAssociation from E66 to E65
R63. dataInputAssociation from E58 to E20
R64. dataOutputAssociation from E20 to E31
R65. dataInputAssociation from E31 to E40
R66. sequenceFlow from E29 to E25
R67. sequenceFlow from E25 to E28
R68. sequenceFlow from E28 to E36 "No"
R69. sequenceFlow from E28 to E3 "Yes"
R70. sequenceFlow from E3 to E26
R71. sequenceFlow from E59 to E57
R72. sequenceFlow from E59 to E62
R73. sequenceFlow from E57 to E60
R74. sequenceFlow from E62 to E60
R75. sequenceFlow from E60 to E61
R76. sequenceFlow from E1 to E59
R77. sequenceFlow from E26 to E1
R78. sequenceFlow from E61 to E63 "No"
R79. sequenceFlow from E61 to E55 "Yes"
R80. sequenceFlow from E63 to E64 "Yes"
R81. sequenceFlow from E63 to E65 "No"
R82. sequenceFlow from E65 to E1
R83. sequenceFlow from E64 to E55
R84. sequenceFlow from E55 to E56 "No"
R85. sequenceFlow from E55 to E51 "Yes"
R86. sequenceFlow from E51 to E15 "No"
R87. sequenceFlow from E15 to E26
R88. sequenceFlow from E51 to E3 "Yes"
R89. messageFlow from E17 to E68 "Issue Announcement"
R90. messageFlow from E18 to E68 "Deadline Warning"
R91. messageFlow from E26 to E68 "Vote Announcement"
R92. messageFlow from E68 to E48 "Vote"
R93. messageFlow from E32 to E68 "Deadline Warning"
R94. messageFlow from E62 to E68 "Vote Results"
R95. messageFlow from E65 to E68 "Vote announcement with Warning"
R96. messageFlow from E40 to E68 "Change Vote Message"
