Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 67 elemen dan 84 hubungan.
Judul: IIS_Erlangen

Elemen:
E1. participant "Applicant"
E2. lane (tanpa label) (di dalam E1)
E3. task "Fill out application form" (di dalam E2)
E4. task "Receive rejection" (di dalam E2)
E5. exclusiveGateway (tanpa label) (di dalam E2)
E6. task "Add certificates of further language skills" (di dalam E2)
E7. task "Add certificate of bachelor degree" (di dalam E2)
E8. exclusiveGateway (tanpa label) (di dalam E2)
E9. exclusiveGateway (tanpa label) (di dalam E2)
E10. exclusiveGateway (tanpa label) (di dalam E2)
E11. endEvent (tanpa label) (di dalam E2)
E12. task "Complete application" (di dalam E2)
E13. task "Compare and send application" (di dalam E2)
E14. task "Take interview" (di dalam E2)
E15. parallelGateway (tanpa label) (di dalam E2)
E16. parallelGateway (tanpa label) (di dalam E2)
E17. parallelGateway (tanpa label) (di dalam E2)
E18. parallelGateway (tanpa label) (di dalam E2)
E19. exclusiveGateway (tanpa label) (di dalam E2)
E20. exclusiveGateway (tanpa label) (di dalam E2)
E21. startEvent (tanpa label) (di dalam E2)
E22. intermediateCatchEvent dengan messageEventDefinition (tanpa label) (di dalam E2)
E23. task "Create and add CV" (di dalam E2)
E24. task "Add certificates of qualification" (di dalam E2)
E25. exclusiveGateway (tanpa label) (di dalam E2)
E26. exclusiveGateway (tanpa label) (di dalam E2)
E27. task "Receive acceptance" (di dalam E2)
E28. task "Immatriculate" (di dalam E2)
E29. exclusiveGateway (tanpa label) (di dalam E2)
E30. task "Create and add English letter of motivation" (di dalam E2)
E31. task "Add certificate of English language" (di dalam E2)
E32. task "Add certificate of German language" (di dalam E2)
E33. exclusiveGateway "German?" (di dalam E2)
E34. exclusiveGateway (tanpa label) (di dalam E2)
E35. participant "University of Erlangen"
E36. lane "Enrollment Administrations" (di dalam E35)
E37. task "Check application in time" (di dalam E36)
E38. task "Send rejection" (di dalam E36)
E39. task "Receive application" (di dalam E36)
E40. parallelGateway (tanpa label) (di dalam E36)
E41. exclusiveGateway (tanpa label) (di dalam E36)
E42. startEvent dengan messageEventDefinition (tanpa label) (di dalam E36)
E43. endEvent (tanpa label) (di dalam E36)
E44. parallelGateway (tanpa label) (di dalam E36)
E45. exclusiveGateway "Complete and in time?" (di dalam E36)
E46. exclusiveGateway (tanpa label) (di dalam E36)
E47. task "Send acceptance" (di dalam E36)
E48. task "Check application complete" (di dalam E36)
E49. task "Hand application over to examining board" (di dalam E36)
E50. lane "Examining Board" (di dalam E35)
E51. task "Reject application" (di dalam E50)
E52. task "Accept application" (di dalam E50)
E53. task "Score bachelors grade" (di dalam E50)
E54. exclusiveGateway (tanpa label) (di dalam E50)
E55. task "Receive application" (di dalam E50)
E56. task "Score motivation" (di dalam E50)
E57. task "Sum scores" (di dalam E50)
E58. parallelGateway (tanpa label) (di dalam E50)
E59. exclusiveGateway (tanpa label) (di dalam E50)
E60. parallelGateway (tanpa label) (di dalam E50)
E61. exclusiveGateway (tanpa label) (di dalam E50)
E62. task "Score qualifications" (di dalam E50)
E63. task "Invite applicant for appointment" (di dalam E50)
E64. task "Appoint applicant" (di dalam E50)
E65. task "Make decision" (di dalam E50)
E66. exclusiveGateway (tanpa label) (di dalam E50)
E67. task "Attach additional requirements" (di dalam E50)

Hubungan:
R1. messageFlow dari E63 ke E22
R2. messageFlow dari E47 ke E27
R3. messageFlow dari E13 ke E42
R4. messageFlow dari E38 ke E4
R5. sequenceFlow dari E39 ke E40
R6. sequenceFlow dari E40 ke E37
R7. sequenceFlow dari E40 ke E48
R8. sequenceFlow dari E37 ke E44
R9. sequenceFlow dari E48 ke E44
R10. sequenceFlow dari E44 ke E45
R11. sequenceFlow dari E45 ke E49
R12. sequenceFlow dari E55 ke E58
R13. sequenceFlow dari E58 ke E53
R14. sequenceFlow dari E58 ke E56
R15. sequenceFlow dari E58 ke E62
R16. sequenceFlow dari E53 ke E60
R17. sequenceFlow dari E56 ke E60
R18. sequenceFlow dari E62 ke E60
R19. sequenceFlow dari E60 ke E57
R20. sequenceFlow dari E49 ke E55
R21. sequenceFlow dari E57 ke E59
R22. sequenceFlow dari E63 ke E64
R23. sequenceFlow dari E64 ke E65
R24. sequenceFlow dari E65 ke E66
R25. sequenceFlow dari E61 ke E52
R26. sequenceFlow dari E67 ke E61
R27. sequenceFlow dari E66 ke E67 "Applicant qualified under constraints"
R28. sequenceFlow dari E66 ke E54 "Applicant not qualified"
R29. sequenceFlow dari E54 ke E51
R30. sequenceFlow dari E45 ke E46
R31. sequenceFlow dari E51 ke E46
R32. sequenceFlow dari E46 ke E38
R33. sequenceFlow dari E52 ke E47
R34. sequenceFlow dari E42 ke E39
R35. sequenceFlow dari E66 ke E61 "Applicant qualified"
R36. sequenceFlow dari E59 ke E54 "Less than 50 points"
R37. sequenceFlow dari E59 ke E61 "More than 70 points"
R38. sequenceFlow dari E59 ke E63 "50-69 points"
R39. sequenceFlow dari E47 ke E41
R40. sequenceFlow dari E38 ke E41
R41. sequenceFlow dari E41 ke E43
R42. sequenceFlow dari E21 ke E12
R43. sequenceFlow dari E12 ke E15
R44. sequenceFlow dari E15 ke E3
R45. sequenceFlow dari E15 ke E7
R46. sequenceFlow dari E15 ke E23
R47. sequenceFlow dari E15 ke E30
R48. sequenceFlow dari E15 ke E31
R49. sequenceFlow dari E15 ke E33
R50. sequenceFlow dari E32 ke E34
R51. sequenceFlow dari E33 ke E34 "Yes"
R52. sequenceFlow dari E33 ke E32 "No"
R53. sequenceFlow dari E3 ke E16
R54. sequenceFlow dari E7 ke E16
R55. sequenceFlow dari E23 ke E16
R56. sequenceFlow dari E30 ke E16
R57. sequenceFlow dari E31 ke E16
R58. sequenceFlow dari E34 ke E16
R59. sequenceFlow dari E16 ke E17
R60. sequenceFlow dari E17 ke E8
R61. sequenceFlow dari E8 ke E6
R62. sequenceFlow dari E6 ke E9
R63. sequenceFlow dari E8 ke E9
R64. sequenceFlow dari E17 ke E25
R65. sequenceFlow dari E24 ke E26
R66. sequenceFlow dari E25 ke E24
R67. sequenceFlow dari E25 ke E26
R68. sequenceFlow dari E26 ke E18
R69. sequenceFlow dari E9 ke E18
R70. sequenceFlow dari E18 ke E13
R71. sequenceFlow dari E28 ke E10
R72. sequenceFlow dari E27 ke E28
R73. sequenceFlow dari E4 ke E10
R74. sequenceFlow dari E10 ke E11
R75. sequenceFlow dari E13 ke E19
R76. sequenceFlow dari E19 ke E22
R77. sequenceFlow dari E22 ke E14
R78. sequenceFlow dari E14 ke E20
R79. sequenceFlow dari E20 ke E5
R80. sequenceFlow dari E20 ke E29
R81. sequenceFlow dari E19 ke E5
R82. sequenceFlow dari E5 ke E4
R83. sequenceFlow dari E19 ke E29
R84. sequenceFlow dari E29 ke E27
