Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 44 elemen dan 53 hubungan.
Judul: Frankfurt

Elemen:
E1. participant "Applicant"
E2. lane (tanpa label) (di dalam E1)
E3. intermediateCatchEvent dengan messageEventDefinition "Accepted" (di dalam E2)
E4. intermediateCatchEvent dengan messageEventDefinition (tanpa label) (di dalam E2)
E5. intermediateCatchEvent dengan messageEventDefinition "Provisional acceptance confirmed" (di dalam E2)
E6. task "Apply online" (di dalam E2)
E7. task "Send documents by post" (di dalam E2)
E8. task "Wait for results" (di dalam E2)
E9. task "Wait for bachelor's certificate" (di dalam E2)
E10. task "Send bachelor's certificate" (di dalam E2)
E11. exclusiveGateway (tanpa label) (di dalam E2)
E12. eventBasedGateway (tanpa label) (di dalam E2)
E13. exclusiveGateway (tanpa label) (di dalam E2)
E14. exclusiveGateway (tanpa label) (di dalam E2)
E15. exclusiveGateway (tanpa label) (di dalam E2)
E16. exclusiveGateway (tanpa label) (di dalam E2)
E17. startEvent (tanpa label) (di dalam E2)
E18. intermediateCatchEvent dengan messageEventDefinition "Accepted provisionally" (di dalam E2)
E19. intermediateCatchEvent dengan messageEventDefinition "Certificate received" (di dalam E2)
E20. endEvent (tanpa label) (di dalam E2)
E21. task "Take oral exam" (di dalam E2)
E22. intermediateCatchEvent dengan messageEventDefinition "Provisional acceptance cancelled" (di dalam E2)
E23. intermediateCatchEvent dengan messageEventDefinition "Rejected" (di dalam E2)
E24. participant "Goethe University Frankfurt"
E25. lane (tanpa label) (di dalam E24)
E26. task "Send letter of acceptance" (di dalam E25)
E27. task "Conduct oral examination" (di dalam E25)
E28. task "Confirm provisional acceptance" (di dalam E25)
E29. task "Check documents" (di dalam E25)
E30. task "Evaluate" (di dalam E25)
E31. task "Send letter of provisional acceptance" (di dalam E25)
E32. task "Wait for Bachelor's certificate" (di dalam E25)
E33. task "Check certificate" (di dalam E25)
E34. exclusiveGateway (tanpa label) (di dalam E25)
E35. exclusiveGateway (tanpa label) (di dalam E25)
E36. exclusiveGateway (tanpa label) (di dalam E25)
E37. exclusiveGateway (tanpa label) (di dalam E25)
E38. exclusiveGateway (tanpa label) (di dalam E25)
E39. exclusiveGateway (tanpa label) (di dalam E25)
E40. startEvent dengan messageEventDefinition (tanpa label) (di dalam E25)
E41. intermediateCatchEvent dengan messageEventDefinition "Certificate received" (di dalam E25)
E42. endEvent (tanpa label) (di dalam E25)
E43. task "Cancel provisional acceptance" (di dalam E25)
E44. task "Send letter of rejection" (di dalam E25)

Hubungan:
R1. messageFlow dari E28 ke E5
R2. messageFlow dari E31 ke E18
R3. messageFlow dari E10 ke E41
R4. messageFlow dari E44 ke E23
R5. messageFlow dari E7 ke E40
R6. messageFlow dari E43 ke E22
R7. messageFlow dari E26 ke E3
R8. sequenceFlow dari E17 ke E6
R9. sequenceFlow dari E6 ke E7
R10. sequenceFlow dari E14 ke E4 "Average grade is good or better"
R11. sequenceFlow dari E7 ke E11
R12. sequenceFlow dari E21 ke E13
R13. sequenceFlow dari E11 ke E21 "Less than 16 CP in mathematics"
R14. sequenceFlow dari E13 ke E8
R15. sequenceFlow dari E8 ke E12
R16. sequenceFlow dari E12 ke E18
R17. sequenceFlow dari E12 ke E3
R18. sequenceFlow dari E12 ke E23
R19. sequenceFlow dari E18 ke E9
R20. sequenceFlow dari E9 ke E19
R21. sequenceFlow dari E19 ke E10
R22. sequenceFlow dari E10 ke E14
R23. sequenceFlow dari E4 ke E5
R24. sequenceFlow dari E14 ke E22 "Average grade is less than good"
R25. sequenceFlow dari E22 ke E15
R26. sequenceFlow dari E5 ke E15
R27. sequenceFlow dari E15 ke E16
R28. sequenceFlow dari E23 ke E16
R29. sequenceFlow dari E3 ke E16
R30. sequenceFlow dari E16 ke E20
R31. sequenceFlow dari E11 ke E13 "Sufficient CP in mathematics"
R32. sequenceFlow dari E29 ke E36
R33. sequenceFlow dari E37 ke E30
R34. sequenceFlow dari E30 ke E34
R35. sequenceFlow dari E34 ke E44
R36. sequenceFlow dari E34 ke E26
R37. sequenceFlow dari E34 ke E31
R38. sequenceFlow dari E35 ke E42
R39. sequenceFlow dari E31 ke E32
R40. sequenceFlow dari E32 ke E41
R41. sequenceFlow dari E40 ke E29
R42. sequenceFlow dari E36 ke E27
R43. sequenceFlow dari E27 ke E37
R44. sequenceFlow dari E36 ke E37
R45. sequenceFlow dari E44 ke E35
R46. sequenceFlow dari E26 ke E35
R47. sequenceFlow dari E41 ke E33
R48. sequenceFlow dari E33 ke E38
R49. sequenceFlow dari E38 ke E28
R50. sequenceFlow dari E38 ke E43
R51. sequenceFlow dari E43 ke E39
R52. sequenceFlow dari E28 ke E39
R53. sequenceFlow dari E39 ke E35
