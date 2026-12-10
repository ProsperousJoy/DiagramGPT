Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 38 elemen dan 44 hubungan.
Judul: TU_Munich

Elemen:
E1. participant "Applicant"
E2. lane (tanpa label) (di dalam E1)
E3. intermediateCatchEvent dengan messageEventDefinition "Accepted" (di dalam E2)
E4. intermediateCatchEvent dengan messageEventDefinition "Accepted" (di dalam E2)
E5. task "Apply online" (di dalam E2)
E6. task "Send documents by post" (di dalam E2)
E7. task "Wait for results" (di dalam E2)
E8. task "Go to the interview" (di dalam E2)
E9. eventBasedGateway (tanpa label) (di dalam E2)
E10. eventBasedGateway (tanpa label) (di dalam E2)
E11. exclusiveGateway (tanpa label) (di dalam E2)
E12. exclusiveGateway (tanpa label) (di dalam E2)
E13. startEvent (tanpa label) (di dalam E2)
E14. intermediateCatchEvent dengan messageEventDefinition "Invited to an interview" (di dalam E2)
E15. endEvent (tanpa label) (di dalam E2)
E16. intermediateCatchEvent dengan messageEventDefinition "Rejected" (di dalam E2)
E17. intermediateCatchEvent dengan messageEventDefinition "Rejected" (di dalam E2)
E18. participant "Technical University Munich"
E19. lane "Admission Office" (di dalam E18)
E20. task "Check bachelor's degree" (di dalam E19)
E21. exclusiveGateway (tanpa label) (di dalam E19)
E22. startEvent dengan messageEventDefinition "Documents received" (di dalam E19)
E23. task "Check documents" (di dalam E19)
E24. task "Forward documents" (di dalam E19)
E25. exclusiveGateway (tanpa label) (di dalam E19)
E26. endEvent (tanpa label) (di dalam E19)
E27. lane "Department of Informatics" (di dalam E18)
E28. task "Send interview invitation" (di dalam E27)
E29. task "Send letter of rejection" (di dalam E27)
E30. exclusiveGateway (tanpa label) (di dalam E27)
E31. task "Evaluate" (di dalam E27)
E32. task "Send letter of rejection" (di dalam E27)
E33. task "Conduct interview" (di dalam E27)
E34. exclusiveGateway (tanpa label) (di dalam E27)
E35. exclusiveGateway (tanpa label) (di dalam E27)
E36. exclusiveGateway (tanpa label) (di dalam E27)
E37. task "Send letter of acceptance" (di dalam E27)
E38. task "Send letter of acceptance" (di dalam E27)

Hubungan:
R1. messageFlow dari E29 ke E16
R2. messageFlow dari E28 ke E14
R3. messageFlow dari E37 ke E4
R4. messageFlow dari E32 ke E17
R5. messageFlow dari E38 ke E3
R6. messageFlow dari E6 ke E22
R7. sequenceFlow dari E20 ke E21
R8. sequenceFlow dari E23 ke E24
R9. sequenceFlow dari E24 ke E31
R10. sequenceFlow dari E31 ke E34
R11. sequenceFlow dari E34 ke E28
R12. sequenceFlow dari E22 ke E20
R13. sequenceFlow dari E21 ke E23 "Bridging courses <=30 CP"
R14. sequenceFlow dari E34 ke E32
R15. sequenceFlow dari E34 ke E38
R16. sequenceFlow dari E32 ke E35
R17. sequenceFlow dari E38 ke E35
R18. sequenceFlow dari E28 ke E35
R19. sequenceFlow dari E35 ke E33
R20. sequenceFlow dari E33 ke E36
R21. sequenceFlow dari E36 ke E29
R22. sequenceFlow dari E36 ke E37
R23. sequenceFlow dari E37 ke E30
R24. sequenceFlow dari E29 ke E30
R25. sequenceFlow dari E30 ke E25
R26. sequenceFlow dari E25 ke E26
R27. sequenceFlow dari E21 ke E25 "Bridging courses >30 CP"
R28. sequenceFlow dari E13 ke E5
R29. sequenceFlow dari E5 ke E6
R30. sequenceFlow dari E6 ke E7
R31. sequenceFlow dari E7 ke E9
R32. sequenceFlow dari E8 ke E10
R33. sequenceFlow dari E10 ke E4
R34. sequenceFlow dari E10 ke E16
R35. sequenceFlow dari E16 ke E11
R36. sequenceFlow dari E4 ke E11
R37. sequenceFlow dari E11 ke E12
R38. sequenceFlow dari E12 ke E15
R39. sequenceFlow dari E9 ke E17
R40. sequenceFlow dari E9 ke E3
R41. sequenceFlow dari E3 ke E12
R42. sequenceFlow dari E17 ke E12
R43. sequenceFlow dari E14 ke E8
R44. sequenceFlow dari E9 ke E14
