Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 96 elemen dan 113 hubungan.
Judul: Muenster

Elemen:
E1. participant "Münster"
E2. lane "Applicant" (di dalam E1)
E3. task "upload bachelor's degree / transcript of records / diploma supplement" (di dalam E2)
E4. task "Receive rejection for course of studies" (di dalam E2)
E5. task "Upload university entrance certificate" (di dalam E2)
E6. task "Receive rejection" (di dalam E2)
E7. exclusiveGateway (tanpa label) (di dalam E2)
E8. exclusiveGateway (tanpa label) (di dalam E2)
E9. intermediateCatchEvent dengan messageEventDefinition (tanpa label) (di dalam E2)
E10. task "Choose courses of studies" (di dalam E2)
E11. task "Complete online interview" (di dalam E2)
E12. exclusiveGateway (tanpa label) (di dalam E2)
E13. startEvent (tanpa label) (di dalam E2)
E14. task "Receive application form" (di dalam E2)
E15. task "Upload letter of motivation" (di dalam E2)
E16. task "Print out and sign application form" (di dalam E2)
E17. task "Collect additional required documents" (di dalam E2)
E18. task "Send application form and documents" (di dalam E2)
E19. task "Not take interview" (di dalam E2)
E20. parallelGateway (tanpa label) (di dalam E2)
E21. parallelGateway (tanpa label) (di dalam E2)
E22. eventBasedGateway (tanpa label) (di dalam E2)
E23. task "Upload cv" (di dalam E2)
E24. task "Receive acceptance" (di dalam E2)
E25. task "Take interview" (di dalam E2)
E26. task "Enrollment" (di dalam E2)
E27. exclusiveGateway (tanpa label) (di dalam E2)
E28. exclusiveGateway (tanpa label) (di dalam E2)
E29. exclusiveGateway (tanpa label) (di dalam E2)
E30. exclusiveGateway (tanpa label) (di dalam E2)
E31. intermediateCatchEvent dengan messageEventDefinition (tanpa label) (di dalam E2)
E32. endEvent (tanpa label) (di dalam E2)
E33. task "Upload course description" (di dalam E2)
E34. task "Upload language certificate" (di dalam E2)
E35. exclusiveGateway (tanpa label) (di dalam E2)
E36. exclusiveGateway (tanpa label) (di dalam E2)
E37. participant "Online Application System"
E38. lane (tanpa label) (di dalam E37)
E39. task "Reject interview" (di dalam E38)
E40. task "Update status of application" (di dalam E38)
E41. exclusiveGateway (tanpa label) (di dalam E38)
E42. endEvent (tanpa label) (di dalam E38)
E43. task "Check responses" (di dalam E38)
E44. exclusiveGateway "Meet the basic requirements?" (di dalam E38)
E45. exclusiveGateway (tanpa label) (di dalam E38)
E46. exclusiveGateway (tanpa label) (di dalam E38)
E47. startEvent dengan messageEventDefinition (tanpa label) (di dalam E38)
E48. task "Send application form" (di dalam E38)
E49. intermediateCatchEvent dengan messageEventDefinition (tanpa label) (di dalam E38)
E50. participant "Application Office"
E51. lane (tanpa label) (di dalam E50)
E52. task "Send acceptance" (di dalam E51)
E53. task "Check application in time EU countries" (di dalam E51)
E54. task "Receive and sort application" (di dalam E51)
E55. task "Check citizenship" (di dalam E51)
E56. task "Update application system" (di dalam E51)
E57. exclusiveGateway (tanpa label) (di dalam E51)
E58. exclusiveGateway (tanpa label) (di dalam E51)
E59. exclusiveGateway "In time?" (di dalam E51)
E60. exclusiveGateway (tanpa label) (di dalam E51)
E61. exclusiveGateway (tanpa label) (di dalam E51)
E62. exclusiveGateway (tanpa label) (di dalam E51)
E63. exclusiveGateway (tanpa label) (di dalam E51)
E64. startEvent dengan messageEventDefinition (tanpa label) (di dalam E51)
E65. endEvent (tanpa label) (di dalam E51)
E66. task "Send rejection" (di dalam E51)
E67. task "Check application in time non-EU countries" (di dalam E51)
E68. task "Check application complete" (di dalam E51)
E69. task "Send application to selection committee" (di dalam E51)
E70. exclusiveGateway (tanpa label) (di dalam E51)
E71. intermediateCatchEvent dengan messageEventDefinition (tanpa label) (di dalam E51)
E72. participant "Selection committee"
E73. lane (tanpa label) (di dalam E72)
E74. task "Mark applicant as not suitable" (di dalam E73)
E75. task "Mark applicant as not qualified" (di dalam E73)
E76. task "Reject applicant" (di dalam E73)
E77. task "Check and evaluate application" (di dalam E73)
E78. exclusiveGateway (tanpa label) (di dalam E73)
E79. task "Receive application" (di dalam E73)
E80. task "Send information to application office" (di dalam E73)
E81. task "Create ranking" (di dalam E73)
E82. task "Invite applicant for interview" (di dalam E73)
E83. task "Do the interview" (di dalam E73)
E84. task "Discuss qualification" (di dalam E73)
E85. exclusiveGateway (tanpa label) (di dalam E73)
E86. exclusiveGateway (tanpa label) (di dalam E73)
E87. parallelGateway (tanpa label) (di dalam E73)
E88. parallelGateway (tanpa label) (di dalam E73)
E89. exclusiveGateway (tanpa label) (di dalam E73)
E90. startEvent dengan messageEventDefinition (tanpa label) (di dalam E73)
E91. endEvent (tanpa label) (di dalam E73)
E92. task "Create transcript of applicant" (di dalam E73)
E93. task "Mark applicant as qualified" (di dalam E73)
E94. task "Accept applicant" (di dalam E73)
E95. exclusiveGateway (tanpa label) (di dalam E73)
E96. task "Mark applicant as suitable" (di dalam E73)

Hubungan:
R1. messageFlow dari E11 ke E47
R2. messageFlow dari E48 ke E14
R3. messageFlow dari E52 ke E24
R4. messageFlow dari E39 ke E4
R5. messageFlow dari E18 ke E64
R6. messageFlow dari E66 ke E6
R7. messageFlow dari E56 ke E49
R8. messageFlow dari E69 ke E90
R9. messageFlow dari E80 ke E71
R10. sequenceFlow dari E13 ke E10
R11. sequenceFlow dari E10 ke E11
R12. sequenceFlow dari E14 ke E20
R13. sequenceFlow dari E20 ke E3
R14. sequenceFlow dari E20 ke E5
R15. sequenceFlow dari E20 ke E15
R16. sequenceFlow dari E20 ke E23
R17. sequenceFlow dari E20 ke E33
R18. sequenceFlow dari E33 ke E21
R19. sequenceFlow dari E23 ke E21
R20. sequenceFlow dari E15 ke E21
R21. sequenceFlow dari E5 ke E21
R22. sequenceFlow dari E3 ke E21
R23. sequenceFlow dari E34 ke E36
R24. sequenceFlow dari E35 ke E34
R25. sequenceFlow dari E35 ke E36
R26. sequenceFlow dari E20 ke E35
R27. sequenceFlow dari E36 ke E21
R28. sequenceFlow dari E21 ke E16
R29. sequenceFlow dari E16 ke E17
R30. sequenceFlow dari E17 ke E18
R31. sequenceFlow dari E30 ke E32
R32. sequenceFlow dari E4 ke E30
R33. sequenceFlow dari E11 ke E12
R34. sequenceFlow dari E12 ke E4
R35. sequenceFlow dari E12 ke E14
R36. sequenceFlow dari E18 ke E22
R37. sequenceFlow dari E22 ke E9
R38. sequenceFlow dari E22 ke E31
R39. sequenceFlow dari E9 ke E7
R40. sequenceFlow dari E31 ke E27
R41. sequenceFlow dari E27 ke E19
R42. sequenceFlow dari E19 ke E7
R43. sequenceFlow dari E27 ke E25
R44. sequenceFlow dari E7 ke E8
R45. sequenceFlow dari E28 ke E8
R46. sequenceFlow dari E8 ke E6
R47. sequenceFlow dari E28 ke E24
R48. sequenceFlow dari E24 ke E26
R49. sequenceFlow dari E26 ke E29
R50. sequenceFlow dari E6 ke E29
R51. sequenceFlow dari E29 ke E30
R52. sequenceFlow dari E25 ke E28
R53. sequenceFlow dari E79 ke E87
R54. sequenceFlow dari E87 ke E77
R55. sequenceFlow dari E87 ke E92
R56. sequenceFlow dari E92 ke E88
R57. sequenceFlow dari E77 ke E88
R58. sequenceFlow dari E88 ke E81
R59. sequenceFlow dari E81 ke E89
R60. sequenceFlow dari E89 ke E96
R61. sequenceFlow dari E89 ke E74
R62. sequenceFlow dari E89 ke E82
R63. sequenceFlow dari E96 ke E95
R64. sequenceFlow dari E84 ke E85
R65. sequenceFlow dari E85 ke E93
R66. sequenceFlow dari E85 ke E75
R67. sequenceFlow dari E75 ke E78
R68. sequenceFlow dari E78 ke E76
R69. sequenceFlow dari E93 ke E95
R70. sequenceFlow dari E95 ke E94
R71. sequenceFlow dari E76 ke E86
R72. sequenceFlow dari E94 ke E86
R73. sequenceFlow dari E86 ke E80
R74. sequenceFlow dari E90 ke E79
R75. sequenceFlow dari E80 ke E91
R76. sequenceFlow dari E74 ke E78
R77. sequenceFlow dari E82 ke E83
R78. sequenceFlow dari E83 ke E84
R79. sequenceFlow dari E54 ke E55
R80. sequenceFlow dari E55 ke E57
R81. sequenceFlow dari E57 ke E53
R82. sequenceFlow dari E57 ke E67
R83. sequenceFlow dari E53 ke E58
R84. sequenceFlow dari E67 ke E58
R85. sequenceFlow dari E58 ke E59
R86. sequenceFlow dari E59 ke E61
R87. sequenceFlow dari E59 ke E68
R88. sequenceFlow dari E62 ke E56
R89. sequenceFlow dari E56 ke E63
R90. sequenceFlow dari E63 ke E52
R91. sequenceFlow dari E63 ke E66
R92. sequenceFlow dari E64 ke E54
R93. sequenceFlow dari E69 ke E71
R94. sequenceFlow dari E68 ke E70
R95. sequenceFlow dari E70 ke E69
R96. sequenceFlow dari E70 ke E61
R97. sequenceFlow dari E61 ke E62
R98. sequenceFlow dari E71 ke E62
R99. sequenceFlow dari E66 ke E60
R100. sequenceFlow dari E52 ke E60
R101. sequenceFlow dari E60 ke E65
R102. sequenceFlow dari E43 ke E44
R103. sequenceFlow dari E44 ke E39 "No"
R104. sequenceFlow dari E44 ke E48 "Yes"
R105. sequenceFlow dari E47 ke E43
R106. sequenceFlow dari E48 ke E45
R107. sequenceFlow dari E39 ke E45
R108. sequenceFlow dari E45 ke E46
R109. sequenceFlow dari E46 ke E40
R110. sequenceFlow dari E40 ke E41
R111. sequenceFlow dari E41 ke E49
R112. sequenceFlow dari E41 ke E42
R113. sequenceFlow dari E49 ke E46
