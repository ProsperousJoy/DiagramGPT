Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 63 elemen dan 68 hubungan.
Judul: Hohenheim

Elemen:
E1. participant "Hohenheim"
E2. lane "Applicant" (di dalam E1)
E3. task "Receiving acceptance letter" (di dalam E2)
E4. task "Enrollment" (di dalam E2)
E5. exclusiveGateway (tanpa label) (di dalam E2)
E6. task "Print out the online application form (GER)" (di dalam E2)
E7. task "Choose master program" (di dalam E2)
E8. task "Complete and send application form online" (di dalam E2)
E9. task "Receive application number and passwort" (di dalam E2)
E10. task "Send all the requirements to the secretarial office for students" (di dalam E2)
E11. task "Waiting for the response" (di dalam E2)
E12. task "Reservation place" (di dalam E2)
E13. task "Providing the missing documents" (di dalam E2)
E14. exclusiveGateway (tanpa label) (di dalam E2)
E15. exclusiveGateway (tanpa label) (di dalam E2)
E16. exclusiveGateway (tanpa label) (di dalam E2)
E17. exclusiveGateway (tanpa label) (di dalam E2)
E18. startEvent (tanpa label) (di dalam E2)
E19. endEvent (tanpa label) (di dalam E2)
E20. task "Print out the online application form (INT)" (di dalam E2)
E21. task "Rejection" (di dalam E2)
E22. participant "Application System"
E23. lane (tanpa label) (di dalam E22)
E24. task "Document online applications" (di dalam E23)
E25. task "Allocate an application number and password to each applicant" (di dalam E23)
E26. startEvent dengan messageEventDefinition (tanpa label) (di dalam E23)
E27. intermediateCatchEvent dengan messageEventDefinition (tanpa label) (di dalam E23)
E28. endEvent (tanpa label) (di dalam E23)
E29. participant "Secreterial office for students"
E30. lane (tanpa label) (di dalam E29)
E31. task "Mark as not complete" (di dalam E30)
E32. task "Rejection" (di dalam E30)
E33. task "Publishing the letters" (di dalam E30)
E34. task "Receiving the written applications" (di dalam E30)
E35. task "Checking if complete" (di dalam E30)
E36. exclusiveGateway (tanpa label) (di dalam E30)
E37. parallelGateway (tanpa label) (di dalam E30)
E38. exclusiveGateway (tanpa label) (di dalam E30)
E39. parallelGateway (tanpa label) (di dalam E30)
E40. startEvent (tanpa label) (di dalam E30)
E41. endEvent (tanpa label) (di dalam E30)
E42. task "Update the applicant status" (di dalam E30)
E43. task "Mark as complete" (di dalam E30)
E44. task "Send documents to selection committee" (di dalam E30)
E45. intermediateCatchEvent dengan messageEventDefinition (tanpa label) (di dalam E30)
E46. participant "Admission Committee"
E47. lane (tanpa label) (di dalam E46)
E48. task "requirements are not met or low ranking" (di dalam E47)
E49. task "proposed as rejected" (di dalam E47)
E50. task "Rank application on scale from 1 to 10" (di dalam E47)
E51. task "Receive application" (di dalam E47)
E52. task "proof of uni degree provided" (di dalam E47)
E53. task "proposed as reserved" (di dalam E47)
E54. task "Final confirmation by head of the university" (di dalam E47)
E55. parallelGateway (tanpa label) (di dalam E47)
E56. parallelGateway (tanpa label) (di dalam E47)
E57. exclusiveGateway (tanpa label) (di dalam E47)
E58. exclusiveGateway (tanpa label) (di dalam E47)
E59. startEvent dengan messageEventDefinition (tanpa label) (di dalam E47)
E60. endEvent (tanpa label) (di dalam E47)
E61. task "Assessment of application" (di dalam E47)
E62. task "high ranking requirements are met" (di dalam E47)
E63. task "proposed as accepted" (di dalam E47)

Hubungan:
R1. messageFlow dari E33 ke E12
R2. messageFlow dari E54 ke E45
R3. messageFlow dari E10 ke E34
R4. messageFlow dari E8 ke E26
R5. messageFlow dari E25 ke E9
R6. messageFlow dari E44 ke E59
R7. messageFlow dari E42 ke E27
R8. messageFlow dari E33 ke E3
R9. messageFlow dari E33 ke E21
R10. sequenceFlow dari E18 ke E7
R11. sequenceFlow dari E7 ke E8
R12. sequenceFlow dari E9 ke E14
R13. sequenceFlow dari E14 ke E6
R14. sequenceFlow dari E14 ke E20
R15. sequenceFlow dari E15 ke E10
R16. sequenceFlow dari E20 ke E15
R17. sequenceFlow dari E6 ke E15
R18. sequenceFlow dari E16 ke E3
R19. sequenceFlow dari E16 ke E12
R20. sequenceFlow dari E16 ke E21
R21. sequenceFlow dari E12 ke E13
R22. sequenceFlow dari E13 ke E5
R23. sequenceFlow dari E3 ke E5
R24. sequenceFlow dari E4 ke E17
R25. sequenceFlow dari E5 ke E4
R26. sequenceFlow dari E21 ke E17
R27. sequenceFlow dari E17 ke E19
R28. sequenceFlow dari E8 ke E9
R29. sequenceFlow dari E10 ke E11
R30. sequenceFlow dari E11 ke E16
R31. sequenceFlow dari E51 ke E55
R32. sequenceFlow dari E55 ke E50
R33. sequenceFlow dari E55 ke E61
R34. sequenceFlow dari E50 ke E56
R35. sequenceFlow dari E61 ke E56
R36. sequenceFlow dari E56 ke E57
R37. sequenceFlow dari E57 ke E52
R38. sequenceFlow dari E57 ke E48
R39. sequenceFlow dari E57 ke E62
R40. sequenceFlow dari E62 ke E63
R41. sequenceFlow dari E52 ke E53
R42. sequenceFlow dari E48 ke E49
R43. sequenceFlow dari E53 ke E58
R44. sequenceFlow dari E49 ke E58
R45. sequenceFlow dari E63 ke E58
R46. sequenceFlow dari E58 ke E54
R47. sequenceFlow dari E59 ke E51
R48. sequenceFlow dari E54 ke E60
R49. sequenceFlow dari E34 ke E35
R50. sequenceFlow dari E35 ke E36
R51. sequenceFlow dari E36 ke E43
R52. sequenceFlow dari E36 ke E31
R53. sequenceFlow dari E43 ke E44
R54. sequenceFlow dari E31 ke E32
R55. sequenceFlow dari E32 ke E38
R56. sequenceFlow dari E38 ke E39
R57. sequenceFlow dari E39 ke E33
R58. sequenceFlow dari E39 ke E42
R59. sequenceFlow dari E42 ke E37
R60. sequenceFlow dari E33 ke E37
R61. sequenceFlow dari E40 ke E34
R62. sequenceFlow dari E44 ke E45
R63. sequenceFlow dari E45 ke E38
R64. sequenceFlow dari E37 ke E41
R65. sequenceFlow dari E24 ke E25
R66. sequenceFlow dari E26 ke E24
R67. sequenceFlow dari E25 ke E27
R68. sequenceFlow dari E27 ke E28
