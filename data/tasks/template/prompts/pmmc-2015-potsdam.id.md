Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 68 elemen dan 84 hubungan.
Judul: Potsdam

Elemen:
E1. participant "Applicant"
E2. lane (tanpa label) (di dalam E1)
E3. task "Fill out application form" (di dalam E2)
E4. task "Receive rejection" (di dalam E2)
E5. task "Add certificate of bachelor degree" (di dalam E2)
E6. task "Add recommendations" (di dalam E2)
E7. exclusiveGateway (tanpa label) (di dalam E2)
E8. exclusiveGateway (tanpa label) (di dalam E2)
E9. task "Complete application" (di dalam E2)
E10. task "Send application" (di dalam E2)
E11. parallelGateway (tanpa label) (di dalam E2)
E12. parallelGateway (tanpa label) (di dalam E2)
E13. parallelGateway (tanpa label) (di dalam E2)
E14. parallelGateway (tanpa label) (di dalam E2)
E15. exclusiveGateway (tanpa label) (di dalam E2)
E16. startEvent (tanpa label) (di dalam E2)
E17. exclusiveGateway (tanpa label) (di dalam E2)
E18. endEvent (tanpa label) (di dalam E2)
E19. task "Create and add CV" (di dalam E2)
E20. task "Add certificates of qualification" (di dalam E2)
E21. exclusiveGateway (tanpa label) (di dalam E2)
E22. exclusiveGateway (tanpa label) (di dalam E2)
E23. task "Create and add letter of motivation" (di dalam E2)
E24. task "Add case-of-hardship certificate" (di dalam E2)
E25. task "Receive acceptance" (di dalam E2)
E26. task "Immatriculate" (di dalam E2)
E27. exclusiveGateway (tanpa label) (di dalam E2)
E28. exclusiveGateway (tanpa label) (di dalam E2)
E29. task "Add certificate of German language" (di dalam E2)
E30. exclusiveGateway "German?" (di dalam E2)
E31. exclusiveGateway (tanpa label) (di dalam E2)
E32. participant (tanpa label)
E33. lane "Enrollment Administration" (di dalam E32)
E34. task "Check application in time" (di dalam E33)
E35. task "Send rejection" (di dalam E33)
E36. task "Receive application" (di dalam E33)
E37. parallelGateway (tanpa label) (di dalam E33)
E38. parallelGateway (tanpa label) (di dalam E33)
E39. exclusiveGateway "Complete and in time?" (di dalam E33)
E40. startEvent dengan messageEventDefinition (tanpa label) (di dalam E33)
E41. exclusiveGateway (tanpa label) (di dalam E33)
E42. endEvent (tanpa label) (di dalam E33)
E43. task "Check application complete" (di dalam E33)
E44. task "Hand application over to examining board" (di dalam E33)
E45. task "Send acceptance" (di dalam E33)
E46. lane "Examining Board" (di dalam E32)
E47. task "Check if bachelor equivalent to Uni Potsdam" (di dalam E46)
E48. task "Reject application" (di dalam E46)
E49. exclusiveGateway (tanpa label) (di dalam E46)
E50. task "Accept application" (di dalam E46)
E51. task "Set additional requirements" (di dalam E46)
E52. exclusiveGateway (tanpa label) (di dalam E46)
E53. exclusiveGateway (tanpa label) (di dalam E46)
E54. task "Rank case" (di dalam E46)
E55. exclusiveGateway (tanpa label) (di dalam E46)
E56. exclusiveGateway "Case of hardship?" (di dalam E46)
E57. exclusiveGateway "Hardship sufficient?" (di dalam E46)
E58. task "Score bachelors grade by §7(1)(a) * 51" (di dalam E46)
E59. exclusiveGateway "Score >= 600?" (di dalam E46)
E60. exclusiveGateway (tanpa label) (di dalam E46)
E61. exclusiveGateway (tanpa label) (di dalam E46)
E62. exclusiveGateway (tanpa label) (di dalam E46)
E63. task "Score qualifications by §7(1)(b) * 34" (di dalam E46)
E64. task "Sum scores" (di dalam E46)
E65. task "Add additional requirements" (di dalam E46)
E66. parallelGateway (tanpa label) (di dalam E46)
E67. parallelGateway (tanpa label) (di dalam E46)
E68. task "Score qualifications by §7(1)(c) * 15" (di dalam E46)

Hubungan:
R1. messageFlow dari E35 ke E4
R2. messageFlow dari E10 ke E40
R3. messageFlow dari E45 ke E25
R4. sequenceFlow dari E37 ke E34
R5. sequenceFlow dari E37 ke E43
R6. sequenceFlow dari E34 ke E38
R7. sequenceFlow dari E43 ke E38
R8. sequenceFlow dari E38 ke E39
R9. sequenceFlow dari E39 ke E44
R10. sequenceFlow dari E47 ke E49
R11. sequenceFlow dari E49 ke E51
R12. sequenceFlow dari E49 ke E55
R13. sequenceFlow dari E52 ke E48
R14. sequenceFlow dari E55 ke E56
R15. sequenceFlow dari E54 ke E57
R16. sequenceFlow dari E56 ke E62 "No"
R17. sequenceFlow dari E66 ke E58
R18. sequenceFlow dari E51 ke E55
R19. sequenceFlow dari E57 ke E53 "Yes"
R20. sequenceFlow dari E57 ke E62 "No"
R21. sequenceFlow dari E66 ke E63
R22. sequenceFlow dari E66 ke E68
R23. sequenceFlow dari E68 ke E67
R24. sequenceFlow dari E63 ke E67
R25. sequenceFlow dari E58 ke E67
R26. sequenceFlow dari E67 ke E64
R27. sequenceFlow dari E64 ke E59
R28. sequenceFlow dari E53 ke E50
R29. sequenceFlow dari E59 ke E52 "Yes"
R30. sequenceFlow dari E60 ke E65
R31. sequenceFlow dari E65 ke E61
R32. sequenceFlow dari E60 ke E61
R33. sequenceFlow dari E59 ke E60 "No"
R34. sequenceFlow dari E61 ke E53
R35. sequenceFlow dari E50 ke E45
R36. sequenceFlow dari E48 ke E35
R37. sequenceFlow dari E40 ke E36
R38. sequenceFlow dari E36 ke E37
R39. sequenceFlow dari E44 ke E47
R40. sequenceFlow dari E49 ke E52
R41. sequenceFlow dari E56 ke E54 "Yes"
R42. sequenceFlow dari E62 ke E66
R43. sequenceFlow dari E35 ke E41
R44. sequenceFlow dari E45 ke E41
R45. sequenceFlow dari E41 ke E42
R46. sequenceFlow dari E16 ke E9
R47. sequenceFlow dari E9 ke E11
R48. sequenceFlow dari E11 ke E3
R49. sequenceFlow dari E11 ke E5
R50. sequenceFlow dari E11 ke E19
R51. sequenceFlow dari E11 ke E23
R52. sequenceFlow dari E11 ke E30
R53. sequenceFlow dari E29 ke E31
R54. sequenceFlow dari E30 ke E31 "Yes"
R55. sequenceFlow dari E30 ke E29 "No"
R56. sequenceFlow dari E3 ke E12
R57. sequenceFlow dari E5 ke E12
R58. sequenceFlow dari E19 ke E12
R59. sequenceFlow dari E23 ke E12
R60. sequenceFlow dari E31 ke E12
R61. sequenceFlow dari E13 ke E7
R62. sequenceFlow dari E7 ke E6
R63. sequenceFlow dari E6 ke E8
R64. sequenceFlow dari E7 ke E8
R65. sequenceFlow dari E13 ke E21
R66. sequenceFlow dari E20 ke E22
R67. sequenceFlow dari E21 ke E20
R68. sequenceFlow dari E21 ke E22
R69. sequenceFlow dari E22 ke E14
R70. sequenceFlow dari E8 ke E14
R71. sequenceFlow dari E12 ke E13
R72. sequenceFlow dari E24 ke E28
R73. sequenceFlow dari E27 ke E24
R74. sequenceFlow dari E27 ke E28
R75. sequenceFlow dari E13 ke E27
R76. sequenceFlow dari E28 ke E14
R77. sequenceFlow dari E14 ke E10
R78. sequenceFlow dari E25 ke E26
R79. sequenceFlow dari E26 ke E17
R80. sequenceFlow dari E17 ke E18
R81. sequenceFlow dari E4 ke E17
R82. sequenceFlow dari E10 ke E15
R83. sequenceFlow dari E15 ke E4
R84. sequenceFlow dari E15 ke E25
