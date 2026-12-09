Draw the following BPMN diagram in BPMN 2.0 XML. It has 67 elements and 84 relationships.
Title: IIS_Erlangen

Elements:
E1. participant "Applicant"
E2. lane (no label) (inside E1)
E3. task "Fill out application form" (inside E2)
E4. task "Receive rejection" (inside E2)
E5. exclusiveGateway (no label) (inside E2)
E6. task "Add certificates of further language skills" (inside E2)
E7. task "Add certificate of bachelor degree" (inside E2)
E8. exclusiveGateway (no label) (inside E2)
E9. exclusiveGateway (no label) (inside E2)
E10. exclusiveGateway (no label) (inside E2)
E11. endEvent (no label) (inside E2)
E12. task "Complete application" (inside E2)
E13. task "Compare and send application" (inside E2)
E14. task "Take interview" (inside E2)
E15. parallelGateway (no label) (inside E2)
E16. parallelGateway (no label) (inside E2)
E17. parallelGateway (no label) (inside E2)
E18. parallelGateway (no label) (inside E2)
E19. exclusiveGateway (no label) (inside E2)
E20. exclusiveGateway (no label) (inside E2)
E21. startEvent (no label) (inside E2)
E22. intermediateCatchEvent with messageEventDefinition (no label) (inside E2)
E23. task "Create and add CV" (inside E2)
E24. task "Add certificates of qualification" (inside E2)
E25. exclusiveGateway (no label) (inside E2)
E26. exclusiveGateway (no label) (inside E2)
E27. task "Receive acceptance" (inside E2)
E28. task "Immatriculate" (inside E2)
E29. exclusiveGateway (no label) (inside E2)
E30. task "Create and add English letter of motivation" (inside E2)
E31. task "Add certificate of English language" (inside E2)
E32. task "Add certificate of German language" (inside E2)
E33. exclusiveGateway "German?" (inside E2)
E34. exclusiveGateway (no label) (inside E2)
E35. participant "University of Erlangen"
E36. lane "Enrollment Administrations" (inside E35)
E37. task "Check application in time" (inside E36)
E38. task "Send rejection" (inside E36)
E39. task "Receive application" (inside E36)
E40. parallelGateway (no label) (inside E36)
E41. exclusiveGateway (no label) (inside E36)
E42. startEvent with messageEventDefinition (no label) (inside E36)
E43. endEvent (no label) (inside E36)
E44. parallelGateway (no label) (inside E36)
E45. exclusiveGateway "Complete and in time?" (inside E36)
E46. exclusiveGateway (no label) (inside E36)
E47. task "Send acceptance" (inside E36)
E48. task "Check application complete" (inside E36)
E49. task "Hand application over to examining board" (inside E36)
E50. lane "Examining Board" (inside E35)
E51. task "Reject application" (inside E50)
E52. task "Accept application" (inside E50)
E53. task "Score bachelors grade" (inside E50)
E54. exclusiveGateway (no label) (inside E50)
E55. task "Receive application" (inside E50)
E56. task "Score motivation" (inside E50)
E57. task "Sum scores" (inside E50)
E58. parallelGateway (no label) (inside E50)
E59. exclusiveGateway (no label) (inside E50)
E60. parallelGateway (no label) (inside E50)
E61. exclusiveGateway (no label) (inside E50)
E62. task "Score qualifications" (inside E50)
E63. task "Invite applicant for appointment" (inside E50)
E64. task "Appoint applicant" (inside E50)
E65. task "Make decision" (inside E50)
E66. exclusiveGateway (no label) (inside E50)
E67. task "Attach additional requirements" (inside E50)

Relationships:
R1. messageFlow from E63 to E22
R2. messageFlow from E47 to E27
R3. messageFlow from E13 to E42
R4. messageFlow from E38 to E4
R5. sequenceFlow from E39 to E40
R6. sequenceFlow from E40 to E37
R7. sequenceFlow from E40 to E48
R8. sequenceFlow from E37 to E44
R9. sequenceFlow from E48 to E44
R10. sequenceFlow from E44 to E45
R11. sequenceFlow from E45 to E49
R12. sequenceFlow from E55 to E58
R13. sequenceFlow from E58 to E53
R14. sequenceFlow from E58 to E56
R15. sequenceFlow from E58 to E62
R16. sequenceFlow from E53 to E60
R17. sequenceFlow from E56 to E60
R18. sequenceFlow from E62 to E60
R19. sequenceFlow from E60 to E57
R20. sequenceFlow from E49 to E55
R21. sequenceFlow from E57 to E59
R22. sequenceFlow from E63 to E64
R23. sequenceFlow from E64 to E65
R24. sequenceFlow from E65 to E66
R25. sequenceFlow from E61 to E52
R26. sequenceFlow from E67 to E61
R27. sequenceFlow from E66 to E67 "Applicant qualified under constraints"
R28. sequenceFlow from E66 to E54 "Applicant not qualified"
R29. sequenceFlow from E54 to E51
R30. sequenceFlow from E45 to E46
R31. sequenceFlow from E51 to E46
R32. sequenceFlow from E46 to E38
R33. sequenceFlow from E52 to E47
R34. sequenceFlow from E42 to E39
R35. sequenceFlow from E66 to E61 "Applicant qualified"
R36. sequenceFlow from E59 to E54 "Less than 50 points"
R37. sequenceFlow from E59 to E61 "More than 70 points"
R38. sequenceFlow from E59 to E63 "50-69 points"
R39. sequenceFlow from E47 to E41
R40. sequenceFlow from E38 to E41
R41. sequenceFlow from E41 to E43
R42. sequenceFlow from E21 to E12
R43. sequenceFlow from E12 to E15
R44. sequenceFlow from E15 to E3
R45. sequenceFlow from E15 to E7
R46. sequenceFlow from E15 to E23
R47. sequenceFlow from E15 to E30
R48. sequenceFlow from E15 to E31
R49. sequenceFlow from E15 to E33
R50. sequenceFlow from E32 to E34
R51. sequenceFlow from E33 to E34 "Yes"
R52. sequenceFlow from E33 to E32 "No"
R53. sequenceFlow from E3 to E16
R54. sequenceFlow from E7 to E16
R55. sequenceFlow from E23 to E16
R56. sequenceFlow from E30 to E16
R57. sequenceFlow from E31 to E16
R58. sequenceFlow from E34 to E16
R59. sequenceFlow from E16 to E17
R60. sequenceFlow from E17 to E8
R61. sequenceFlow from E8 to E6
R62. sequenceFlow from E6 to E9
R63. sequenceFlow from E8 to E9
R64. sequenceFlow from E17 to E25
R65. sequenceFlow from E24 to E26
R66. sequenceFlow from E25 to E24
R67. sequenceFlow from E25 to E26
R68. sequenceFlow from E26 to E18
R69. sequenceFlow from E9 to E18
R70. sequenceFlow from E18 to E13
R71. sequenceFlow from E28 to E10
R72. sequenceFlow from E27 to E28
R73. sequenceFlow from E4 to E10
R74. sequenceFlow from E10 to E11
R75. sequenceFlow from E13 to E19
R76. sequenceFlow from E19 to E22
R77. sequenceFlow from E22 to E14
R78. sequenceFlow from E14 to E20
R79. sequenceFlow from E20 to E5
R80. sequenceFlow from E20 to E29
R81. sequenceFlow from E19 to E5
R82. sequenceFlow from E5 to E4
R83. sequenceFlow from E19 to E29
R84. sequenceFlow from E29 to E27
