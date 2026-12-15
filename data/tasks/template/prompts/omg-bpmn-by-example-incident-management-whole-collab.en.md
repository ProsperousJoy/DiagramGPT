Draw the following BPMN diagram in BPMN 2.0 XML. It has 41 elements and 44 relationships.
Title: Incident Management(Whole Collab)

Elements:
E1. participant "VIP customer"
E2. participant "Key account manager"
E3. manualTask "Explain solution" (inside E2)
E4. endEvent (no label) (inside E2)
E5. manualTask "Get problem description" (inside E2)
E6. manualTask "Send mail to support system" (inside E2)
E7. exclusiveGateway "Can handle myself?" (inside E2)
E8. intermediateCatchEvent with messageEventDefinition "Answer received" (inside E2)
E9. startEvent with messageEventDefinition "Customer has a problem" (inside E2)
E10. participant "Trouble Ticket System"
E11. lane "1st level support" (inside E10)
E12. scriptTask "Open ticket" (inside E11)
E13. userTask "edit 1st level ticket" (inside E11)
E14. sendTask "Send mail to account manager" (inside E11)
E15. scriptTask "Close ticket" (inside E11)
E16. exclusiveGateway "Result?" (inside E11)
E17. startEvent with messageEventDefinition "Issue received" (inside E11)
E18. endEvent (no label) (inside E11)
E19. lane "2nd level support" (inside E10)
E20. userTask "edit 2nd level ticket" (inside E19)
E21. exclusiveGateway "Result?" (inside E19)
E22. serviceTask "Insert issue into product backlog" (inside E19)
E23. participant "1st Level Support Agent"
E24. participant "2nd level support agent"
E25. manualTask "Classify ticket" (inside E23)
E26. manualTask "Handle 1st level issue" (inside E23)
E27. manualTask "Document 1st level result" (inside E23)
E28. manualTask "Handle 2nd level issue" (inside E24)
E29. manualTask "Document 2nd level result" (inside E24)
E30. exclusiveGateway "Unsure?" (inside E24)
E31. endEvent (no label) (inside E23)
E32. startEvent with messageEventDefinition "Ticket received" (inside E23)
E33. startEvent with messageEventDefinition "Ticket received" (inside E24)
E34. endEvent (no label) (inside E24)
E35. manualTask "Ask developer" (inside E24)
E36. textAnnotation "Sometimes opinion of development is needed" (inside E24)
E37. participant "Software developer"
E38. manualTask "Examine problem" (inside E37)
E39. manualTask "Provide feedback for 2nd level support" (inside E37)
E40. endEvent (no label) (inside E37)
E41. startEvent with messageEventDefinition "Request from support" (inside E37)

Relationships:
R1. sequenceFlow from E41 to E38
R2. sequenceFlow from E38 to E39
R3. sequenceFlow from E39 to E40
R4. sequenceFlow from E17 to E12
R5. sequenceFlow from E12 to E13
R6. sequenceFlow from E13 to E16
R7. sequenceFlow from E16 to E14 "Issue resolved"
R8. sequenceFlow from E14 to E15
R9. sequenceFlow from E15 to E18
R10. sequenceFlow from E16 to E20 "2nd level issue"
R11. sequenceFlow from E20 to E21
R12. sequenceFlow from E21 to E14 "Issue resolved"
R13. sequenceFlow from E22 to E14
R14. sequenceFlow from E21 to E22 "Fix in Next release"
R15. sequenceFlow from E32 to E25
R16. sequenceFlow from E25 to E26
R17. sequenceFlow from E26 to E27
R18. sequenceFlow from E27 to E31
R19. sequenceFlow from E9 to E5
R20. sequenceFlow from E5 to E7
R21. sequenceFlow from E7 to E6 "no"
R22. sequenceFlow from E7 to E3 "yes"
R23. sequenceFlow from E6 to E8
R24. sequenceFlow from E8 to E3
R25. sequenceFlow from E3 to E4
R26. sequenceFlow from E33 to E28
R27. sequenceFlow from E28 to E30
R28. sequenceFlow from E30 to E29 "no"
R29. sequenceFlow from E30 to E35 "yes"
R30. sequenceFlow from E35 to E29
R31. sequenceFlow from E29 to E34
R32. association from E36 to E30
R33. messageFlow from E35 to E41
R34. messageFlow from E39 to E35
R35. messageFlow from E13 to E32
R36. messageFlow from E27 to E13
R37. messageFlow from E20 to E33
R38. messageFlow from E29 to E20
R39. messageFlow from E6 to E17
R40. messageFlow from E1 to E9
R41. messageFlow from E3 to E1
R42. messageFlow from E14 to E8
R43. messageFlow from E5 to E1
R44. messageFlow from E1 to E5
