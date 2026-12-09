Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 54 elemen dan 56 hubungan.
Judul: Incident Management - coll chor

Elemen:
E1. participant "VIP customer"
E2. choreographyTask "Customer Has a Problem"
E3. participant "VIP customer"
E4. choreographyTask "Get problem description"
E5. choreographyTask "Explain solution"
E6. exclusiveGateway "Can handle myself?"
E7. endEvent (tanpa label)
E8. startEvent (tanpa label)
E9. participant "Key Account Manager"
E10. participant "Key account manager"
E11. manualTask "Explain solution" (di dalam E10)
E12. endEvent (tanpa label) (di dalam E10)
E13. choreographyTask "Provide feedback for account manager"
E14. choreographyTask "Ask 1st level support"
E15. exclusiveGateway "Result?"
E16. manualTask "Get problem description" (di dalam E10)
E17. manualTask "Ask 1st level support" (di dalam E10)
E18. exclusiveGateway "Can handle It myself?" (di dalam E10)
E19. startEvent dengan messageEventDefinition "Customer has a problem" (di dalam E10)
E20. intermediateCatchEvent dengan messageEventDefinition "Answer received" (di dalam E10)
E21. participant "1st level support agent"
E22. choreographyTask "Ask 2nd level support"
E23. choreographyTask "Provide feedback for 1st level support"
E24. exclusiveGateway "Unsure?"
E25. participant "2nd level support agent"
E26. participant "1st Level Support Agent"
E27. choreographyTask "Ask developer"
E28. choreographyTask "Provide feedback for 2nd level support"
E29. manualTask "Handle 1st level issue" (di dalam E26)
E30. manualTask "Provide feedback for account manager" (di dalam E26)
E31. exclusiveGateway "Result?" (di dalam E26)
E32. startEvent dengan messageEventDefinition "issue" (di dalam E26)
E33. endEvent (tanpa label) (di dalam E26)
E34. participant "Software developer"
E35. manualTask "Ask 2nd level support" (di dalam E26)
E36. intermediateCatchEvent dengan messageEventDefinition "Answer recevied" (di dalam E26)
E37. participant "2nd level support agent"
E38. manualTask "Handle 2nd level issue" (di dalam E37)
E39. manualTask "Provide feedback for 1st level support" (di dalam E37)
E40. exclusiveGateway "Unsure?" (di dalam E37)
E41. exclusiveGateway (tanpa label) (di dalam E37)
E42. exclusiveGateway "Result?" (di dalam E37)
E43. endEvent (tanpa label) (di dalam E37)
E44. startEvent dengan messageEventDefinition "Ticket received" (di dalam E37)
E45. manualTask "Insert into product backlog" (di dalam E37)
E46. manualTask "Ask developer" (di dalam E37)
E47. textAnnotation "Some issues cannot get fixed right now but should be fixed in next release" (di dalam E37)
E48. intermediateCatchEvent dengan messageEventDefinition "Answer received" (di dalam E37)
E49. textAnnotation "Sometimes opinion of development is needed" (di dalam E37)
E50. participant "Software developer"
E51. manualTask "Examine problem" (di dalam E50)
E52. manualTask "Provide feedback for 2nd level support" (di dalam E50)
E53. endEvent (tanpa label) (di dalam E50)
E54. startEvent dengan messageEventDefinition "Request from support" (di dalam E50)

Hubungan:
R1. sequenceFlow dari E54 ke E51
R2. sequenceFlow dari E51 ke E52
R3. sequenceFlow dari E52 ke E53
R4. sequenceFlow dari E31 ke E30 "Issue resolved"
R5. sequenceFlow dari E31 ke E35 "2nd level issue"
R6. sequenceFlow dari E35 ke E36
R7. sequenceFlow dari E36 ke E30
R8. sequenceFlow dari E32 ke E29
R9. sequenceFlow dari E29 ke E31
R10. sequenceFlow dari E30 ke E33
R11. sequenceFlow dari E19 ke E16
R12. sequenceFlow dari E16 ke E18
R13. sequenceFlow dari E18 ke E17 "no"
R14. sequenceFlow dari E18 ke E11 "yes"
R15. sequenceFlow dari E17 ke E20
R16. sequenceFlow dari E11 ke E12
R17. sequenceFlow dari E20 ke E11
R18. sequenceFlow dari E48 ke E41
R19. sequenceFlow dari E42 ke E39 "Issue resolved"
R20. sequenceFlow dari E42 ke E45 "Fix in Next release"
R21. sequenceFlow dari E41 ke E42
R22. sequenceFlow dari E45 ke E39
R23. sequenceFlow dari E44 ke E38
R24. sequenceFlow dari E38 ke E40
R25. sequenceFlow dari E40 ke E41 "no"
R26. sequenceFlow dari E40 ke E46 "yes"
R27. sequenceFlow dari E46 ke E48
R28. sequenceFlow dari E39 ke E43
R29. association dari E49 ke E40
R30. association dari E45 ke E47
R31. sequenceFlow dari E8 ke E2
R32. sequenceFlow dari E6 ke E5 "yes"
R33. sequenceFlow dari E5 ke E7
R34. sequenceFlow dari E15 ke E13 "Issue resolved"
R35. sequenceFlow dari E14 ke E15
R36. sequenceFlow dari E15 ke E22 "2nd level issue"
R37. sequenceFlow dari E24 ke E23 "no"
R38. sequenceFlow dari E24 ke E27 "yes"
R39. sequenceFlow dari E27 ke E28
R40. sequenceFlow dari E28 ke E23
R41. sequenceFlow dari E22 ke E24
R42. sequenceFlow dari E23 ke E13
R43. sequenceFlow dari E13 ke E5
R44. sequenceFlow dari E4 ke E6
R45. sequenceFlow dari E6 ke E14 "no"
R46. sequenceFlow dari E2 ke E4
R47. messageFlow dari E46 ke E54
R48. messageFlow dari E52 ke E48
R49. messageFlow dari E17 ke E32
R50. messageFlow dari E1 ke E19
R51. messageFlow dari E30 ke E20
R52. messageFlow dari E35 ke E44
R53. messageFlow dari E39 ke E36
R54. messageFlow dari E16 ke E1
R55. messageFlow dari E1 ke E16
R56. messageFlow dari E11 ke E1
