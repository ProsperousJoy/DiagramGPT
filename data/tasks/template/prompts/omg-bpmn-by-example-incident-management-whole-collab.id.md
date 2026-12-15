Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 41 elemen dan 44 hubungan.
Judul: Incident Management(Whole Collab)

Elemen:
E1. participant "VIP customer"
E2. participant "Key account manager"
E3. manualTask "Explain solution" (di dalam E2)
E4. endEvent (tanpa label) (di dalam E2)
E5. manualTask "Get problem description" (di dalam E2)
E6. manualTask "Send mail to support system" (di dalam E2)
E7. exclusiveGateway "Can handle myself?" (di dalam E2)
E8. intermediateCatchEvent dengan messageEventDefinition "Answer received" (di dalam E2)
E9. startEvent dengan messageEventDefinition "Customer has a problem" (di dalam E2)
E10. participant "Trouble Ticket System"
E11. lane "1st level support" (di dalam E10)
E12. scriptTask "Open ticket" (di dalam E11)
E13. userTask "edit 1st level ticket" (di dalam E11)
E14. sendTask "Send mail to account manager" (di dalam E11)
E15. scriptTask "Close ticket" (di dalam E11)
E16. exclusiveGateway "Result?" (di dalam E11)
E17. startEvent dengan messageEventDefinition "Issue received" (di dalam E11)
E18. endEvent (tanpa label) (di dalam E11)
E19. lane "2nd level support" (di dalam E10)
E20. userTask "edit 2nd level ticket" (di dalam E19)
E21. exclusiveGateway "Result?" (di dalam E19)
E22. serviceTask "Insert issue into product backlog" (di dalam E19)
E23. participant "1st Level Support Agent"
E24. participant "2nd level support agent"
E25. manualTask "Classify ticket" (di dalam E23)
E26. manualTask "Handle 1st level issue" (di dalam E23)
E27. manualTask "Document 1st level result" (di dalam E23)
E28. manualTask "Handle 2nd level issue" (di dalam E24)
E29. manualTask "Document 2nd level result" (di dalam E24)
E30. exclusiveGateway "Unsure?" (di dalam E24)
E31. endEvent (tanpa label) (di dalam E23)
E32. startEvent dengan messageEventDefinition "Ticket received" (di dalam E23)
E33. startEvent dengan messageEventDefinition "Ticket received" (di dalam E24)
E34. endEvent (tanpa label) (di dalam E24)
E35. manualTask "Ask developer" (di dalam E24)
E36. textAnnotation "Sometimes opinion of development is needed" (di dalam E24)
E37. participant "Software developer"
E38. manualTask "Examine problem" (di dalam E37)
E39. manualTask "Provide feedback for 2nd level support" (di dalam E37)
E40. endEvent (tanpa label) (di dalam E37)
E41. startEvent dengan messageEventDefinition "Request from support" (di dalam E37)

Hubungan:
R1. sequenceFlow dari E41 ke E38
R2. sequenceFlow dari E38 ke E39
R3. sequenceFlow dari E39 ke E40
R4. sequenceFlow dari E17 ke E12
R5. sequenceFlow dari E12 ke E13
R6. sequenceFlow dari E13 ke E16
R7. sequenceFlow dari E16 ke E14 "Issue resolved"
R8. sequenceFlow dari E14 ke E15
R9. sequenceFlow dari E15 ke E18
R10. sequenceFlow dari E16 ke E20 "2nd level issue"
R11. sequenceFlow dari E20 ke E21
R12. sequenceFlow dari E21 ke E14 "Issue resolved"
R13. sequenceFlow dari E22 ke E14
R14. sequenceFlow dari E21 ke E22 "Fix in Next release"
R15. sequenceFlow dari E32 ke E25
R16. sequenceFlow dari E25 ke E26
R17. sequenceFlow dari E26 ke E27
R18. sequenceFlow dari E27 ke E31
R19. sequenceFlow dari E9 ke E5
R20. sequenceFlow dari E5 ke E7
R21. sequenceFlow dari E7 ke E6 "no"
R22. sequenceFlow dari E7 ke E3 "yes"
R23. sequenceFlow dari E6 ke E8
R24. sequenceFlow dari E8 ke E3
R25. sequenceFlow dari E3 ke E4
R26. sequenceFlow dari E33 ke E28
R27. sequenceFlow dari E28 ke E30
R28. sequenceFlow dari E30 ke E29 "no"
R29. sequenceFlow dari E30 ke E35 "yes"
R30. sequenceFlow dari E35 ke E29
R31. sequenceFlow dari E29 ke E34
R32. association dari E36 ke E30
R33. messageFlow dari E35 ke E41
R34. messageFlow dari E39 ke E35
R35. messageFlow dari E13 ke E32
R36. messageFlow dari E27 ke E13
R37. messageFlow dari E20 ke E33
R38. messageFlow dari E29 ke E20
R39. messageFlow dari E6 ke E17
R40. messageFlow dari E1 ke E9
R41. messageFlow dari E3 ke E1
R42. messageFlow dari E14 ke E8
R43. messageFlow dari E5 ke E1
R44. messageFlow dari E1 ke E5
