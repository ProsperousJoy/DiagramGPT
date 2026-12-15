Draw the following BPMN diagram in BPMN 2.0 XML. It has 51 elements and 59 relationships.
Title: FU_Berlin

Elements:
E1. participant "Applicant"
E2. lane (no label) (inside E1)
E3. task "Receive rejection" (inside E2)
E4. task "Fill out application form" (inside E2)
E5. exclusiveGateway (no label) (inside E2)
E6. exclusiveGateway (no label) (inside E2)
E7. endEvent (no label) (inside E2)
E8. task "Add certificate of Bachelor degree" (inside E2)
E9. task "Complete application" (inside E2)
E10. task "Send application" (inside E2)
E11. task "Take interview" (inside E2)
E12. parallelGateway (no label) (inside E2)
E13. exclusiveGateway (no label) (inside E2)
E14. parallelGateway (no label) (inside E2)
E15. exclusiveGateway (no label) (inside E2)
E16. startEvent (no label) (inside E2)
E17. intermediateCatchEvent with messageEventDefinition (no label) (inside E2)
E18. task "Receive acceptance" (inside E2)
E19. task "Immatriculate" (inside E2)
E20. exclusiveGateway (no label) (inside E2)
E21. exclusiveGateway "German?" (inside E2)
E22. exclusiveGateway (no label) (inside E2)
E23. task "Add certificate of German language" (inside E2)
E24. participant "Free University of Berlin"
E25. lane "Enrollment Administrations" (inside E24)
E26. task "Check application in time" (inside E25)
E27. task "Send rejection" (inside E25)
E28. exclusiveGateway (no label) (inside E25)
E29. parallelGateway (no label) (inside E25)
E30. parallelGateway (no label) (inside E25)
E31. exclusiveGateway "Complete and in time?" (inside E25)
E32. startEvent with messageEventDefinition (no label) (inside E25)
E33. task "Rank with other applicants" (inside E25)
E34. exclusiveGateway "Rank sufficient?" (inside E25)
E35. task "Check application complete" (inside E25)
E36. task "Hand application over to examining board" (inside E25)
E37. exclusiveGateway (no label) (inside E25)
E38. endEvent (no label) (inside E25)
E39. task "Send acceptance" (inside E25)
E40. exclusiveGateway (no label) (inside E25)
E41. lane "Examining Board" (inside E24)
E42. task "Check if bachelor is sufficient" (inside E41)
E43. task "Set additional requirements" (inside E41)
E44. task "Check if bachelors-grade within top 85%" (inside E41)
E45. exclusiveGateway (no label) (inside E41)
E46. exclusiveGateway (no label) (inside E41)
E47. exclusiveGateway (no label) (inside E41)
E48. lane "Interviewer" (inside E24)
E49. task "Invite for talk" (inside E48)
E50. task "Talk to applicant" (inside E48)
E51. task "Document" (inside E48)

Relationships:
R1. messageFlow from E39 to E18
R2. messageFlow from E27 to E3
R3. messageFlow from E49 to E17
R4. messageFlow from E10 to E32
R5. sequenceFlow from E29 to E26
R6. sequenceFlow from E29 to E35
R7. sequenceFlow from E26 to E30
R8. sequenceFlow from E35 to E30
R9. sequenceFlow from E30 to E31
R10. sequenceFlow from E31 to E36 "Yes"
R11. sequenceFlow from E42 to E45
R12. sequenceFlow from E43 to E46
R13. sequenceFlow from E46 to E44
R14. sequenceFlow from E44 to E47
R15. sequenceFlow from E49 to E50
R16. sequenceFlow from E50 to E51
R17. sequenceFlow from E51 to E33
R18. sequenceFlow from E33 to E34
R19. sequenceFlow from E28 to E27
R20. sequenceFlow from E40 to E39
R21. sequenceFlow from E45 to E43
R22. sequenceFlow from E47 to E40 "Yes"
R23. sequenceFlow from E34 to E40 "Yes"
R24. sequenceFlow from E32 to E29
R25. sequenceFlow from E31 to E28 "No"
R26. sequenceFlow from E36 to E42
R27. sequenceFlow from E39 to E37
R28. sequenceFlow from E27 to E37
R29. sequenceFlow from E37 to E38
R30. sequenceFlow from E45 to E46 "Degree sufficient"
R31. sequenceFlow from E47 to E49 "No"
R32. sequenceFlow from E34 to E28 "No"
R33. sequenceFlow from E45 to E28 "Degree inaccetable"
R34. sequenceFlow from E12 to E4
R35. sequenceFlow from E16 to E9
R36. sequenceFlow from E9 to E12
R37. sequenceFlow from E12 to E8
R38. sequenceFlow from E12 to E21
R39. sequenceFlow from E21 to E23 "No"
R40. sequenceFlow from E21 to E22 "Yes"
R41. sequenceFlow from E23 to E22
R42. sequenceFlow from E22 to E14
R43. sequenceFlow from E8 to E14
R44. sequenceFlow from E4 to E14
R45. sequenceFlow from E14 to E10
R46. sequenceFlow from E19 to E6
R47. sequenceFlow from E18 to E19
R48. sequenceFlow from E3 to E6
R49. sequenceFlow from E6 to E7
R50. sequenceFlow from E13 to E17
R51. sequenceFlow from E17 to E11
R52. sequenceFlow from E11 to E15
R53. sequenceFlow from E15 to E5
R54. sequenceFlow from E15 to E20
R55. sequenceFlow from E13 to E5
R56. sequenceFlow from E5 to E3
R57. sequenceFlow from E13 to E20
R58. sequenceFlow from E20 to E18
R59. sequenceFlow from E10 to E13
