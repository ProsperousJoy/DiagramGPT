Draw the following BPMN diagram in BPMN 2.0 XML. It has 96 elements and 113 relationships.
Title: Muenster

Elements:
E1. participant "Münster"
E2. lane "Applicant" (inside E1)
E3. task "upload bachelor's degree / transcript of records / diploma supplement" (inside E2)
E4. task "Receive rejection for course of studies" (inside E2)
E5. task "Upload university entrance certificate" (inside E2)
E6. task "Receive rejection" (inside E2)
E7. exclusiveGateway (no label) (inside E2)
E8. exclusiveGateway (no label) (inside E2)
E9. intermediateCatchEvent with messageEventDefinition (no label) (inside E2)
E10. task "Choose courses of studies" (inside E2)
E11. task "Complete online interview" (inside E2)
E12. exclusiveGateway (no label) (inside E2)
E13. startEvent (no label) (inside E2)
E14. task "Receive application form" (inside E2)
E15. task "Upload letter of motivation" (inside E2)
E16. task "Print out and sign application form" (inside E2)
E17. task "Collect additional required documents" (inside E2)
E18. task "Send application form and documents" (inside E2)
E19. task "Not take interview" (inside E2)
E20. parallelGateway (no label) (inside E2)
E21. parallelGateway (no label) (inside E2)
E22. eventBasedGateway (no label) (inside E2)
E23. task "Upload cv" (inside E2)
E24. task "Receive acceptance" (inside E2)
E25. task "Take interview" (inside E2)
E26. task "Enrollment" (inside E2)
E27. exclusiveGateway (no label) (inside E2)
E28. exclusiveGateway (no label) (inside E2)
E29. exclusiveGateway (no label) (inside E2)
E30. exclusiveGateway (no label) (inside E2)
E31. intermediateCatchEvent with messageEventDefinition (no label) (inside E2)
E32. endEvent (no label) (inside E2)
E33. task "Upload course description" (inside E2)
E34. task "Upload language certificate" (inside E2)
E35. exclusiveGateway (no label) (inside E2)
E36. exclusiveGateway (no label) (inside E2)
E37. participant "Online Application System"
E38. lane (no label) (inside E37)
E39. task "Reject interview" (inside E38)
E40. task "Update status of application" (inside E38)
E41. exclusiveGateway (no label) (inside E38)
E42. endEvent (no label) (inside E38)
E43. task "Check responses" (inside E38)
E44. exclusiveGateway "Meet the basic requirements?" (inside E38)
E45. exclusiveGateway (no label) (inside E38)
E46. exclusiveGateway (no label) (inside E38)
E47. startEvent with messageEventDefinition (no label) (inside E38)
E48. task "Send application form" (inside E38)
E49. intermediateCatchEvent with messageEventDefinition (no label) (inside E38)
E50. participant "Application Office"
E51. lane (no label) (inside E50)
E52. task "Send acceptance" (inside E51)
E53. task "Check application in time EU countries" (inside E51)
E54. task "Receive and sort application" (inside E51)
E55. task "Check citizenship" (inside E51)
E56. task "Update application system" (inside E51)
E57. exclusiveGateway (no label) (inside E51)
E58. exclusiveGateway (no label) (inside E51)
E59. exclusiveGateway "In time?" (inside E51)
E60. exclusiveGateway (no label) (inside E51)
E61. exclusiveGateway (no label) (inside E51)
E62. exclusiveGateway (no label) (inside E51)
E63. exclusiveGateway (no label) (inside E51)
E64. startEvent with messageEventDefinition (no label) (inside E51)
E65. endEvent (no label) (inside E51)
E66. task "Send rejection" (inside E51)
E67. task "Check application in time non-EU countries" (inside E51)
E68. task "Check application complete" (inside E51)
E69. task "Send application to selection committee" (inside E51)
E70. exclusiveGateway (no label) (inside E51)
E71. intermediateCatchEvent with messageEventDefinition (no label) (inside E51)
E72. participant "Selection committee"
E73. lane (no label) (inside E72)
E74. task "Mark applicant as not suitable" (inside E73)
E75. task "Mark applicant as not qualified" (inside E73)
E76. task "Reject applicant" (inside E73)
E77. task "Check and evaluate application" (inside E73)
E78. exclusiveGateway (no label) (inside E73)
E79. task "Receive application" (inside E73)
E80. task "Send information to application office" (inside E73)
E81. task "Create ranking" (inside E73)
E82. task "Invite applicant for interview" (inside E73)
E83. task "Do the interview" (inside E73)
E84. task "Discuss qualification" (inside E73)
E85. exclusiveGateway (no label) (inside E73)
E86. exclusiveGateway (no label) (inside E73)
E87. parallelGateway (no label) (inside E73)
E88. parallelGateway (no label) (inside E73)
E89. exclusiveGateway (no label) (inside E73)
E90. startEvent with messageEventDefinition (no label) (inside E73)
E91. endEvent (no label) (inside E73)
E92. task "Create transcript of applicant" (inside E73)
E93. task "Mark applicant as qualified" (inside E73)
E94. task "Accept applicant" (inside E73)
E95. exclusiveGateway (no label) (inside E73)
E96. task "Mark applicant as suitable" (inside E73)

Relationships:
R1. messageFlow from E11 to E47
R2. messageFlow from E48 to E14
R3. messageFlow from E52 to E24
R4. messageFlow from E39 to E4
R5. messageFlow from E18 to E64
R6. messageFlow from E66 to E6
R7. messageFlow from E56 to E49
R8. messageFlow from E69 to E90
R9. messageFlow from E80 to E71
R10. sequenceFlow from E13 to E10
R11. sequenceFlow from E10 to E11
R12. sequenceFlow from E14 to E20
R13. sequenceFlow from E20 to E3
R14. sequenceFlow from E20 to E5
R15. sequenceFlow from E20 to E15
R16. sequenceFlow from E20 to E23
R17. sequenceFlow from E20 to E33
R18. sequenceFlow from E33 to E21
R19. sequenceFlow from E23 to E21
R20. sequenceFlow from E15 to E21
R21. sequenceFlow from E5 to E21
R22. sequenceFlow from E3 to E21
R23. sequenceFlow from E34 to E36
R24. sequenceFlow from E35 to E34
R25. sequenceFlow from E35 to E36
R26. sequenceFlow from E20 to E35
R27. sequenceFlow from E36 to E21
R28. sequenceFlow from E21 to E16
R29. sequenceFlow from E16 to E17
R30. sequenceFlow from E17 to E18
R31. sequenceFlow from E30 to E32
R32. sequenceFlow from E4 to E30
R33. sequenceFlow from E11 to E12
R34. sequenceFlow from E12 to E4
R35. sequenceFlow from E12 to E14
R36. sequenceFlow from E18 to E22
R37. sequenceFlow from E22 to E9
R38. sequenceFlow from E22 to E31
R39. sequenceFlow from E9 to E7
R40. sequenceFlow from E31 to E27
R41. sequenceFlow from E27 to E19
R42. sequenceFlow from E19 to E7
R43. sequenceFlow from E27 to E25
R44. sequenceFlow from E7 to E8
R45. sequenceFlow from E28 to E8
R46. sequenceFlow from E8 to E6
R47. sequenceFlow from E28 to E24
R48. sequenceFlow from E24 to E26
R49. sequenceFlow from E26 to E29
R50. sequenceFlow from E6 to E29
R51. sequenceFlow from E29 to E30
R52. sequenceFlow from E25 to E28
R53. sequenceFlow from E79 to E87
R54. sequenceFlow from E87 to E77
R55. sequenceFlow from E87 to E92
R56. sequenceFlow from E92 to E88
R57. sequenceFlow from E77 to E88
R58. sequenceFlow from E88 to E81
R59. sequenceFlow from E81 to E89
R60. sequenceFlow from E89 to E96
R61. sequenceFlow from E89 to E74
R62. sequenceFlow from E89 to E82
R63. sequenceFlow from E96 to E95
R64. sequenceFlow from E84 to E85
R65. sequenceFlow from E85 to E93
R66. sequenceFlow from E85 to E75
R67. sequenceFlow from E75 to E78
R68. sequenceFlow from E78 to E76
R69. sequenceFlow from E93 to E95
R70. sequenceFlow from E95 to E94
R71. sequenceFlow from E76 to E86
R72. sequenceFlow from E94 to E86
R73. sequenceFlow from E86 to E80
R74. sequenceFlow from E90 to E79
R75. sequenceFlow from E80 to E91
R76. sequenceFlow from E74 to E78
R77. sequenceFlow from E82 to E83
R78. sequenceFlow from E83 to E84
R79. sequenceFlow from E54 to E55
R80. sequenceFlow from E55 to E57
R81. sequenceFlow from E57 to E53
R82. sequenceFlow from E57 to E67
R83. sequenceFlow from E53 to E58
R84. sequenceFlow from E67 to E58
R85. sequenceFlow from E58 to E59
R86. sequenceFlow from E59 to E61
R87. sequenceFlow from E59 to E68
R88. sequenceFlow from E62 to E56
R89. sequenceFlow from E56 to E63
R90. sequenceFlow from E63 to E52
R91. sequenceFlow from E63 to E66
R92. sequenceFlow from E64 to E54
R93. sequenceFlow from E69 to E71
R94. sequenceFlow from E68 to E70
R95. sequenceFlow from E70 to E69
R96. sequenceFlow from E70 to E61
R97. sequenceFlow from E61 to E62
R98. sequenceFlow from E71 to E62
R99. sequenceFlow from E66 to E60
R100. sequenceFlow from E52 to E60
R101. sequenceFlow from E60 to E65
R102. sequenceFlow from E43 to E44
R103. sequenceFlow from E44 to E39 "No"
R104. sequenceFlow from E44 to E48 "Yes"
R105. sequenceFlow from E47 to E43
R106. sequenceFlow from E48 to E45
R107. sequenceFlow from E39 to E45
R108. sequenceFlow from E45 to E46
R109. sequenceFlow from E46 to E40
R110. sequenceFlow from E40 to E41
R111. sequenceFlow from E41 to E49
R112. sequenceFlow from E41 to E42
R113. sequenceFlow from E49 to E46
