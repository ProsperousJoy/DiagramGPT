Draw the following BPMN diagram in BPMN 2.0 XML. It has 68 elements and 84 relationships.
Title: Potsdam

Elements:
E1. participant "Applicant"
E2. lane (no label) (inside E1)
E3. task "Fill out application form" (inside E2)
E4. task "Receive rejection" (inside E2)
E5. task "Add certificate of bachelor degree" (inside E2)
E6. task "Add recommendations" (inside E2)
E7. exclusiveGateway (no label) (inside E2)
E8. exclusiveGateway (no label) (inside E2)
E9. task "Complete application" (inside E2)
E10. task "Send application" (inside E2)
E11. parallelGateway (no label) (inside E2)
E12. parallelGateway (no label) (inside E2)
E13. parallelGateway (no label) (inside E2)
E14. parallelGateway (no label) (inside E2)
E15. exclusiveGateway (no label) (inside E2)
E16. startEvent (no label) (inside E2)
E17. exclusiveGateway (no label) (inside E2)
E18. endEvent (no label) (inside E2)
E19. task "Create and add CV" (inside E2)
E20. task "Add certificates of qualification" (inside E2)
E21. exclusiveGateway (no label) (inside E2)
E22. exclusiveGateway (no label) (inside E2)
E23. task "Create and add letter of motivation" (inside E2)
E24. task "Add case-of-hardship certificate" (inside E2)
E25. task "Receive acceptance" (inside E2)
E26. task "Immatriculate" (inside E2)
E27. exclusiveGateway (no label) (inside E2)
E28. exclusiveGateway (no label) (inside E2)
E29. task "Add certificate of German language" (inside E2)
E30. exclusiveGateway "German?" (inside E2)
E31. exclusiveGateway (no label) (inside E2)
E32. participant (no label)
E33. lane "Enrollment Administration" (inside E32)
E34. task "Check application in time" (inside E33)
E35. task "Send rejection" (inside E33)
E36. task "Receive application" (inside E33)
E37. parallelGateway (no label) (inside E33)
E38. parallelGateway (no label) (inside E33)
E39. exclusiveGateway "Complete and in time?" (inside E33)
E40. startEvent with messageEventDefinition (no label) (inside E33)
E41. exclusiveGateway (no label) (inside E33)
E42. endEvent (no label) (inside E33)
E43. task "Check application complete" (inside E33)
E44. task "Hand application over to examining board" (inside E33)
E45. task "Send acceptance" (inside E33)
E46. lane "Examining Board" (inside E32)
E47. task "Check if bachelor equivalent to Uni Potsdam" (inside E46)
E48. task "Reject application" (inside E46)
E49. exclusiveGateway (no label) (inside E46)
E50. task "Accept application" (inside E46)
E51. task "Set additional requirements" (inside E46)
E52. exclusiveGateway (no label) (inside E46)
E53. exclusiveGateway (no label) (inside E46)
E54. task "Rank case" (inside E46)
E55. exclusiveGateway (no label) (inside E46)
E56. exclusiveGateway "Case of hardship?" (inside E46)
E57. exclusiveGateway "Hardship sufficient?" (inside E46)
E58. task "Score bachelors grade by §7(1)(a) * 51" (inside E46)
E59. exclusiveGateway "Score >= 600?" (inside E46)
E60. exclusiveGateway (no label) (inside E46)
E61. exclusiveGateway (no label) (inside E46)
E62. exclusiveGateway (no label) (inside E46)
E63. task "Score qualifications by §7(1)(b) * 34" (inside E46)
E64. task "Sum scores" (inside E46)
E65. task "Add additional requirements" (inside E46)
E66. parallelGateway (no label) (inside E46)
E67. parallelGateway (no label) (inside E46)
E68. task "Score qualifications by §7(1)(c) * 15" (inside E46)

Relationships:
R1. messageFlow from E35 to E4
R2. messageFlow from E10 to E40
R3. messageFlow from E45 to E25
R4. sequenceFlow from E37 to E34
R5. sequenceFlow from E37 to E43
R6. sequenceFlow from E34 to E38
R7. sequenceFlow from E43 to E38
R8. sequenceFlow from E38 to E39
R9. sequenceFlow from E39 to E44
R10. sequenceFlow from E47 to E49
R11. sequenceFlow from E49 to E51
R12. sequenceFlow from E49 to E55
R13. sequenceFlow from E52 to E48
R14. sequenceFlow from E55 to E56
R15. sequenceFlow from E54 to E57
R16. sequenceFlow from E56 to E62 "No"
R17. sequenceFlow from E66 to E58
R18. sequenceFlow from E51 to E55
R19. sequenceFlow from E57 to E53 "Yes"
R20. sequenceFlow from E57 to E62 "No"
R21. sequenceFlow from E66 to E63
R22. sequenceFlow from E66 to E68
R23. sequenceFlow from E68 to E67
R24. sequenceFlow from E63 to E67
R25. sequenceFlow from E58 to E67
R26. sequenceFlow from E67 to E64
R27. sequenceFlow from E64 to E59
R28. sequenceFlow from E53 to E50
R29. sequenceFlow from E59 to E52 "Yes"
R30. sequenceFlow from E60 to E65
R31. sequenceFlow from E65 to E61
R32. sequenceFlow from E60 to E61
R33. sequenceFlow from E59 to E60 "No"
R34. sequenceFlow from E61 to E53
R35. sequenceFlow from E50 to E45
R36. sequenceFlow from E48 to E35
R37. sequenceFlow from E40 to E36
R38. sequenceFlow from E36 to E37
R39. sequenceFlow from E44 to E47
R40. sequenceFlow from E49 to E52
R41. sequenceFlow from E56 to E54 "Yes"
R42. sequenceFlow from E62 to E66
R43. sequenceFlow from E35 to E41
R44. sequenceFlow from E45 to E41
R45. sequenceFlow from E41 to E42
R46. sequenceFlow from E16 to E9
R47. sequenceFlow from E9 to E11
R48. sequenceFlow from E11 to E3
R49. sequenceFlow from E11 to E5
R50. sequenceFlow from E11 to E19
R51. sequenceFlow from E11 to E23
R52. sequenceFlow from E11 to E30
R53. sequenceFlow from E29 to E31
R54. sequenceFlow from E30 to E31 "Yes"
R55. sequenceFlow from E30 to E29 "No"
R56. sequenceFlow from E3 to E12
R57. sequenceFlow from E5 to E12
R58. sequenceFlow from E19 to E12
R59. sequenceFlow from E23 to E12
R60. sequenceFlow from E31 to E12
R61. sequenceFlow from E13 to E7
R62. sequenceFlow from E7 to E6
R63. sequenceFlow from E6 to E8
R64. sequenceFlow from E7 to E8
R65. sequenceFlow from E13 to E21
R66. sequenceFlow from E20 to E22
R67. sequenceFlow from E21 to E20
R68. sequenceFlow from E21 to E22
R69. sequenceFlow from E22 to E14
R70. sequenceFlow from E8 to E14
R71. sequenceFlow from E12 to E13
R72. sequenceFlow from E24 to E28
R73. sequenceFlow from E27 to E24
R74. sequenceFlow from E27 to E28
R75. sequenceFlow from E13 to E27
R76. sequenceFlow from E28 to E14
R77. sequenceFlow from E14 to E10
R78. sequenceFlow from E25 to E26
R79. sequenceFlow from E26 to E17
R80. sequenceFlow from E17 to E18
R81. sequenceFlow from E4 to E17
R82. sequenceFlow from E10 to E15
R83. sequenceFlow from E15 to E4
R84. sequenceFlow from E15 to E25
