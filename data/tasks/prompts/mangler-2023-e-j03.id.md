Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 42 elemen dan 48 hubungan.
Judul: E_j03

Elemen:
E1. participant "Work Accirdent"
E2. lane "Human Action" (di dalam E1)
E3. textAnnotation "while there is another proposed task" (di dalam E1)
E4. textAnnotation "for each person involved" (di dalam E1)
E5. task "start assesment tool" (di dalam E2)
E6. task "enter incident type" (di dalam E2)
E7. task "further specify incident" (di dalam E2)
E8. task "enter victim's data" (di dalam E2)
E9. task "execute proposed task" (di dalam E2)
E10. exclusiveGateway "victim is student?" (di dalam E2)
E11. exclusiveGateway (tanpa label) (di dalam E2)
E12. startEvent "incident happens" (di dalam E2)
E13. endEvent "everything done" (di dalam E2)
E14. task "enter own data" (di dalam E2)
E15. exclusiveGateway "self employed & accident happened to you ?" (di dalam E2)
E16. lane "Computerized Action" (di dalam E1)
E17. task "add task: contact superiors" (di dalam E16)
E18. task "Accident" (di dalam E16)
E19. exclusiveGateway (tanpa label) (di dalam E16)
E20. exclusiveGateway "person killed/ severely injured?" (di dalam E16)
E21. exclusiveGateway (tanpa label) (di dalam E16)
E22. task "tool starts" (di dalam E16)
E23. task "add task: contact Labour Inspectorate" (di dalam E16)
E24. task "almost accident" (di dalam E16)
E25. task "propose tasks to user" (di dalam E2)
E26. parallelGateway (tanpa label) (di dalam E16)
E27. exclusiveGateway "already reported to safety authorities?" (di dalam E16)
E28. exclusiveGateway (tanpa label) (di dalam E16)
E29. parallelGateway (tanpa label) (di dalam E16)
E30. exclusiveGateway (tanpa label) (di dalam E16)
E31. exclusiveGateway (tanpa label) (di dalam E16)
E32. exclusiveGateway "victim has private insurance?" (di dalam E16)
E33. exclusiveGateway (tanpa label) (di dalam E16)
E34. task "severe safety risk / helth risk" (di dalam E16)
E35. task "add task: contact priavte insurance" (di dalam E16)
E36. task "add task; contact accident insurance" (di dalam E16)
E37. task "defective protective equipment" (di dalam E16)
E38. task "add task: contact accident insurance" (di dalam E16)
E39. parallelGateway (tanpa label) (di dalam E16)
E40. parallelGateway (tanpa label) (di dalam E16)
E41. task "add task: contact principal" (di dalam E16)
E42. textAnnotation "Suppose there is a tool that is used after an incident to collect information about the incident and give instructions on how to proceed" (di dalam E1)

Hubungan:
R1. sequenceFlow dari E5 ke E22
R2. sequenceFlow dari E22 ke E6
R3. sequenceFlow dari E6 ke E21
R4. sequenceFlow dari E21 ke E18
R5. sequenceFlow dari E21 ke E24
R6. sequenceFlow dari E21 ke E34
R7. sequenceFlow dari E21 ke E37
R8. sequenceFlow dari E7 ke E10
R9. sequenceFlow dari E27 ke E23 "no"
R10. sequenceFlow dari E26 ke E36
R11. sequenceFlow dari E26 ke E27
R12. sequenceFlow dari E8 ke E15
R13. sequenceFlow dari E20 ke E26 "yes"
R14. sequenceFlow dari E23 ke E28
R15. sequenceFlow dari E27 ke E28 "yes"
R16. sequenceFlow dari E36 ke E29
R17. sequenceFlow dari E28 ke E29
R18. sequenceFlow dari E29 ke E30
R19. sequenceFlow dari E25 ke E9
R20. sequenceFlow dari E20 ke E17 "no"
R21. sequenceFlow dari E17 ke E30
R22. sequenceFlow dari E30 ke E31
R23. sequenceFlow dari E15 ke E20
R24. sequenceFlow dari E11 ke E14 "yes"
R25. sequenceFlow dari E14 ke E15
R26. sequenceFlow dari E11 ke E8 "no"
R27. sequenceFlow dari E19 ke E7
R28. sequenceFlow dari E18 ke E19
R29. sequenceFlow dari E24 ke E19
R30. sequenceFlow dari E34 ke E19
R31. sequenceFlow dari E37 ke E19
R32. sequenceFlow dari E10 ke E11 "no"
R33. sequenceFlow dari E39 ke E38
R34. sequenceFlow dari E39 ke E41
R35. sequenceFlow dari E10 ke E39 "yes"
R36. sequenceFlow dari E38 ke E40
R37. sequenceFlow dari E41 ke E40
R38. sequenceFlow dari E31 ke E32
R39. sequenceFlow dari E40 ke E31
R40. sequenceFlow dari E32 ke E33 "no"
R41. sequenceFlow dari E33 ke E25
R42. sequenceFlow dari E35 ke E33
R43. sequenceFlow dari E32 ke E35 "yes"
R44. sequenceFlow dari E9 ke E13
R45. sequenceFlow dari E12 ke E5
R46. association dari E42 ke E16
R47. association dari E6 ke E4
R48. association dari E9 ke E3
