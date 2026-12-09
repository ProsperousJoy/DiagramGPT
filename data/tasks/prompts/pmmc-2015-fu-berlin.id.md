Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 51 elemen dan 59 hubungan.
Judul: FU_Berlin

Elemen:
E1. participant "Applicant"
E2. lane (tanpa label) (di dalam E1)
E3. task "Receive rejection" (di dalam E2)
E4. task "Fill out application form" (di dalam E2)
E5. exclusiveGateway (tanpa label) (di dalam E2)
E6. exclusiveGateway (tanpa label) (di dalam E2)
E7. endEvent (tanpa label) (di dalam E2)
E8. task "Add certificate of Bachelor degree" (di dalam E2)
E9. task "Complete application" (di dalam E2)
E10. task "Send application" (di dalam E2)
E11. task "Take interview" (di dalam E2)
E12. parallelGateway (tanpa label) (di dalam E2)
E13. exclusiveGateway (tanpa label) (di dalam E2)
E14. parallelGateway (tanpa label) (di dalam E2)
E15. exclusiveGateway (tanpa label) (di dalam E2)
E16. startEvent (tanpa label) (di dalam E2)
E17. intermediateCatchEvent dengan messageEventDefinition (tanpa label) (di dalam E2)
E18. task "Receive acceptance" (di dalam E2)
E19. task "Immatriculate" (di dalam E2)
E20. exclusiveGateway (tanpa label) (di dalam E2)
E21. exclusiveGateway "German?" (di dalam E2)
E22. exclusiveGateway (tanpa label) (di dalam E2)
E23. task "Add certificate of German language" (di dalam E2)
E24. participant "Free University of Berlin"
E25. lane "Enrollment Administrations" (di dalam E24)
E26. task "Check application in time" (di dalam E25)
E27. task "Send rejection" (di dalam E25)
E28. exclusiveGateway (tanpa label) (di dalam E25)
E29. parallelGateway (tanpa label) (di dalam E25)
E30. parallelGateway (tanpa label) (di dalam E25)
E31. exclusiveGateway "Complete and in time?" (di dalam E25)
E32. startEvent dengan messageEventDefinition (tanpa label) (di dalam E25)
E33. task "Rank with other applicants" (di dalam E25)
E34. exclusiveGateway "Rank sufficient?" (di dalam E25)
E35. task "Check application complete" (di dalam E25)
E36. task "Hand application over to examining board" (di dalam E25)
E37. exclusiveGateway (tanpa label) (di dalam E25)
E38. endEvent (tanpa label) (di dalam E25)
E39. task "Send acceptance" (di dalam E25)
E40. exclusiveGateway (tanpa label) (di dalam E25)
E41. lane "Examining Board" (di dalam E24)
E42. task "Check if bachelor is sufficient" (di dalam E41)
E43. task "Set additional requirements" (di dalam E41)
E44. task "Check if bachelors-grade within top 85%" (di dalam E41)
E45. exclusiveGateway (tanpa label) (di dalam E41)
E46. exclusiveGateway (tanpa label) (di dalam E41)
E47. exclusiveGateway (tanpa label) (di dalam E41)
E48. lane "Interviewer" (di dalam E24)
E49. task "Invite for talk" (di dalam E48)
E50. task "Talk to applicant" (di dalam E48)
E51. task "Document" (di dalam E48)

Hubungan:
R1. messageFlow dari E39 ke E18
R2. messageFlow dari E27 ke E3
R3. messageFlow dari E49 ke E17
R4. messageFlow dari E10 ke E32
R5. sequenceFlow dari E29 ke E26
R6. sequenceFlow dari E29 ke E35
R7. sequenceFlow dari E26 ke E30
R8. sequenceFlow dari E35 ke E30
R9. sequenceFlow dari E30 ke E31
R10. sequenceFlow dari E31 ke E36 "Yes"
R11. sequenceFlow dari E42 ke E45
R12. sequenceFlow dari E43 ke E46
R13. sequenceFlow dari E46 ke E44
R14. sequenceFlow dari E44 ke E47
R15. sequenceFlow dari E49 ke E50
R16. sequenceFlow dari E50 ke E51
R17. sequenceFlow dari E51 ke E33
R18. sequenceFlow dari E33 ke E34
R19. sequenceFlow dari E28 ke E27
R20. sequenceFlow dari E40 ke E39
R21. sequenceFlow dari E45 ke E43
R22. sequenceFlow dari E47 ke E40 "Yes"
R23. sequenceFlow dari E34 ke E40 "Yes"
R24. sequenceFlow dari E32 ke E29
R25. sequenceFlow dari E31 ke E28 "No"
R26. sequenceFlow dari E36 ke E42
R27. sequenceFlow dari E39 ke E37
R28. sequenceFlow dari E27 ke E37
R29. sequenceFlow dari E37 ke E38
R30. sequenceFlow dari E45 ke E46 "Degree sufficient"
R31. sequenceFlow dari E47 ke E49 "No"
R32. sequenceFlow dari E34 ke E28 "No"
R33. sequenceFlow dari E45 ke E28 "Degree inaccetable"
R34. sequenceFlow dari E12 ke E4
R35. sequenceFlow dari E16 ke E9
R36. sequenceFlow dari E9 ke E12
R37. sequenceFlow dari E12 ke E8
R38. sequenceFlow dari E12 ke E21
R39. sequenceFlow dari E21 ke E23 "No"
R40. sequenceFlow dari E21 ke E22 "Yes"
R41. sequenceFlow dari E23 ke E22
R42. sequenceFlow dari E22 ke E14
R43. sequenceFlow dari E8 ke E14
R44. sequenceFlow dari E4 ke E14
R45. sequenceFlow dari E14 ke E10
R46. sequenceFlow dari E19 ke E6
R47. sequenceFlow dari E18 ke E19
R48. sequenceFlow dari E3 ke E6
R49. sequenceFlow dari E6 ke E7
R50. sequenceFlow dari E13 ke E17
R51. sequenceFlow dari E17 ke E11
R52. sequenceFlow dari E11 ke E15
R53. sequenceFlow dari E15 ke E5
R54. sequenceFlow dari E15 ke E20
R55. sequenceFlow dari E13 ke E5
R56. sequenceFlow dari E5 ke E3
R57. sequenceFlow dari E13 ke E20
R58. sequenceFlow dari E20 ke E18
R59. sequenceFlow dari E10 ke E13
