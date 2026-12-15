Draw the following BPMN diagram in BPMN 2.0 XML. It has 54 elements and 56 relationships.
Title: Incident Management - coll chor

Elements:
E1. participant "VIP customer"
E2. choreographyTask "Customer Has a Problem"
E3. participant "VIP customer"
E4. choreographyTask "Get problem description"
E5. choreographyTask "Explain solution"
E6. exclusiveGateway "Can handle myself?"
E7. endEvent (no label)
E8. startEvent (no label)
E9. participant "Key Account Manager"
E10. participant "Key account manager"
E11. manualTask "Explain solution" (inside E10)
E12. endEvent (no label) (inside E10)
E13. choreographyTask "Provide feedback for account manager"
E14. choreographyTask "Ask 1st level support"
E15. exclusiveGateway "Result?"
E16. manualTask "Get problem description" (inside E10)
E17. manualTask "Ask 1st level support" (inside E10)
E18. exclusiveGateway "Can handle It myself?" (inside E10)
E19. startEvent with messageEventDefinition "Customer has a problem" (inside E10)
E20. intermediateCatchEvent with messageEventDefinition "Answer received" (inside E10)
E21. participant "1st level support agent"
E22. choreographyTask "Ask 2nd level support"
E23. choreographyTask "Provide feedback for 1st level support"
E24. exclusiveGateway "Unsure?"
E25. participant "2nd level support agent"
E26. participant "1st Level Support Agent"
E27. choreographyTask "Ask developer"
E28. choreographyTask "Provide feedback for 2nd level support"
E29. manualTask "Handle 1st level issue" (inside E26)
E30. manualTask "Provide feedback for account manager" (inside E26)
E31. exclusiveGateway "Result?" (inside E26)
E32. startEvent with messageEventDefinition "issue" (inside E26)
E33. endEvent (no label) (inside E26)
E34. participant "Software developer"
E35. manualTask "Ask 2nd level support" (inside E26)
E36. intermediateCatchEvent with messageEventDefinition "Answer recevied" (inside E26)
E37. participant "2nd level support agent"
E38. manualTask "Handle 2nd level issue" (inside E37)
E39. manualTask "Provide feedback for 1st level support" (inside E37)
E40. exclusiveGateway "Unsure?" (inside E37)
E41. exclusiveGateway (no label) (inside E37)
E42. exclusiveGateway "Result?" (inside E37)
E43. endEvent (no label) (inside E37)
E44. startEvent with messageEventDefinition "Ticket received" (inside E37)
E45. manualTask "Insert into product backlog" (inside E37)
E46. manualTask "Ask developer" (inside E37)
E47. textAnnotation "Some issues cannot get fixed right now but should be fixed in next release" (inside E37)
E48. intermediateCatchEvent with messageEventDefinition "Answer received" (inside E37)
E49. textAnnotation "Sometimes opinion of development is needed" (inside E37)
E50. participant "Software developer"
E51. manualTask "Examine problem" (inside E50)
E52. manualTask "Provide feedback for 2nd level support" (inside E50)
E53. endEvent (no label) (inside E50)
E54. startEvent with messageEventDefinition "Request from support" (inside E50)

Relationships:
R1. sequenceFlow from E54 to E51
R2. sequenceFlow from E51 to E52
R3. sequenceFlow from E52 to E53
R4. sequenceFlow from E31 to E30 "Issue resolved"
R5. sequenceFlow from E31 to E35 "2nd level issue"
R6. sequenceFlow from E35 to E36
R7. sequenceFlow from E36 to E30
R8. sequenceFlow from E32 to E29
R9. sequenceFlow from E29 to E31
R10. sequenceFlow from E30 to E33
R11. sequenceFlow from E19 to E16
R12. sequenceFlow from E16 to E18
R13. sequenceFlow from E18 to E17 "no"
R14. sequenceFlow from E18 to E11 "yes"
R15. sequenceFlow from E17 to E20
R16. sequenceFlow from E11 to E12
R17. sequenceFlow from E20 to E11
R18. sequenceFlow from E48 to E41
R19. sequenceFlow from E42 to E39 "Issue resolved"
R20. sequenceFlow from E42 to E45 "Fix in Next release"
R21. sequenceFlow from E41 to E42
R22. sequenceFlow from E45 to E39
R23. sequenceFlow from E44 to E38
R24. sequenceFlow from E38 to E40
R25. sequenceFlow from E40 to E41 "no"
R26. sequenceFlow from E40 to E46 "yes"
R27. sequenceFlow from E46 to E48
R28. sequenceFlow from E39 to E43
R29. association from E49 to E40
R30. association from E45 to E47
R31. sequenceFlow from E8 to E2
R32. sequenceFlow from E6 to E5 "yes"
R33. sequenceFlow from E5 to E7
R34. sequenceFlow from E15 to E13 "Issue resolved"
R35. sequenceFlow from E14 to E15
R36. sequenceFlow from E15 to E22 "2nd level issue"
R37. sequenceFlow from E24 to E23 "no"
R38. sequenceFlow from E24 to E27 "yes"
R39. sequenceFlow from E27 to E28
R40. sequenceFlow from E28 to E23
R41. sequenceFlow from E22 to E24
R42. sequenceFlow from E23 to E13
R43. sequenceFlow from E13 to E5
R44. sequenceFlow from E4 to E6
R45. sequenceFlow from E6 to E14 "no"
R46. sequenceFlow from E2 to E4
R47. messageFlow from E46 to E54
R48. messageFlow from E52 to E48
R49. messageFlow from E17 to E32
R50. messageFlow from E1 to E19
R51. messageFlow from E30 to E20
R52. messageFlow from E35 to E44
R53. messageFlow from E39 to E36
R54. messageFlow from E16 to E1
R55. messageFlow from E1 to E16
R56. messageFlow from E11 to E1
