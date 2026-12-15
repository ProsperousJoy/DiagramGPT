Draw the following BPMN diagram in BPMN 2.0 XML. It has 42 elements and 48 relationships.
Title: E_j03

Elements:
E1. participant "Work Accirdent"
E2. lane "Human Action" (inside E1)
E3. textAnnotation "while there is another proposed task" (inside E1)
E4. textAnnotation "for each person involved" (inside E1)
E5. task "start assesment tool" (inside E2)
E6. task "enter incident type" (inside E2)
E7. task "further specify incident" (inside E2)
E8. task "enter victim's data" (inside E2)
E9. task "execute proposed task" (inside E2)
E10. exclusiveGateway "victim is student?" (inside E2)
E11. exclusiveGateway (no label) (inside E2)
E12. startEvent "incident happens" (inside E2)
E13. endEvent "everything done" (inside E2)
E14. task "enter own data" (inside E2)
E15. exclusiveGateway "self employed & accident happened to you ?" (inside E2)
E16. lane "Computerized Action" (inside E1)
E17. task "add task: contact superiors" (inside E16)
E18. task "Accident" (inside E16)
E19. exclusiveGateway (no label) (inside E16)
E20. exclusiveGateway "person killed/ severely injured?" (inside E16)
E21. exclusiveGateway (no label) (inside E16)
E22. task "tool starts" (inside E16)
E23. task "add task: contact Labour Inspectorate" (inside E16)
E24. task "almost accident" (inside E16)
E25. task "propose tasks to user" (inside E2)
E26. parallelGateway (no label) (inside E16)
E27. exclusiveGateway "already reported to safety authorities?" (inside E16)
E28. exclusiveGateway (no label) (inside E16)
E29. parallelGateway (no label) (inside E16)
E30. exclusiveGateway (no label) (inside E16)
E31. exclusiveGateway (no label) (inside E16)
E32. exclusiveGateway "victim has private insurance?" (inside E16)
E33. exclusiveGateway (no label) (inside E16)
E34. task "severe safety risk / helth risk" (inside E16)
E35. task "add task: contact priavte insurance" (inside E16)
E36. task "add task; contact accident insurance" (inside E16)
E37. task "defective protective equipment" (inside E16)
E38. task "add task: contact accident insurance" (inside E16)
E39. parallelGateway (no label) (inside E16)
E40. parallelGateway (no label) (inside E16)
E41. task "add task: contact principal" (inside E16)
E42. textAnnotation "Suppose there is a tool that is used after an incident to collect information about the incident and give instructions on how to proceed" (inside E1)

Relationships:
R1. sequenceFlow from E5 to E22
R2. sequenceFlow from E22 to E6
R3. sequenceFlow from E6 to E21
R4. sequenceFlow from E21 to E18
R5. sequenceFlow from E21 to E24
R6. sequenceFlow from E21 to E34
R7. sequenceFlow from E21 to E37
R8. sequenceFlow from E7 to E10
R9. sequenceFlow from E27 to E23 "no"
R10. sequenceFlow from E26 to E36
R11. sequenceFlow from E26 to E27
R12. sequenceFlow from E8 to E15
R13. sequenceFlow from E20 to E26 "yes"
R14. sequenceFlow from E23 to E28
R15. sequenceFlow from E27 to E28 "yes"
R16. sequenceFlow from E36 to E29
R17. sequenceFlow from E28 to E29
R18. sequenceFlow from E29 to E30
R19. sequenceFlow from E25 to E9
R20. sequenceFlow from E20 to E17 "no"
R21. sequenceFlow from E17 to E30
R22. sequenceFlow from E30 to E31
R23. sequenceFlow from E15 to E20
R24. sequenceFlow from E11 to E14 "yes"
R25. sequenceFlow from E14 to E15
R26. sequenceFlow from E11 to E8 "no"
R27. sequenceFlow from E19 to E7
R28. sequenceFlow from E18 to E19
R29. sequenceFlow from E24 to E19
R30. sequenceFlow from E34 to E19
R31. sequenceFlow from E37 to E19
R32. sequenceFlow from E10 to E11 "no"
R33. sequenceFlow from E39 to E38
R34. sequenceFlow from E39 to E41
R35. sequenceFlow from E10 to E39 "yes"
R36. sequenceFlow from E38 to E40
R37. sequenceFlow from E41 to E40
R38. sequenceFlow from E31 to E32
R39. sequenceFlow from E40 to E31
R40. sequenceFlow from E32 to E33 "no"
R41. sequenceFlow from E33 to E25
R42. sequenceFlow from E35 to E33
R43. sequenceFlow from E32 to E35 "yes"
R44. sequenceFlow from E9 to E13
R45. sequenceFlow from E12 to E5
R46. association from E42 to E16
R47. association from E6 to E4
R48. association from E9 to E3
