Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 42 elemen dan 47 hubungan.
Judul: Wuerzburg

Elemen:
E1. participant "Applicant"
E2. lane (tanpa label) (di dalam E1)
E3. task "Fill in printed form of application for international students" (di dalam E2)
E4. task "Send international application" (di dalam E2)
E5. task "Receive Commitment" (di dalam E2)
E6. task "Matriculate" (di dalam E2)
E7. task "Choose Uni" (di dalam E2)
E8. task "Waiting for response" (di dalam E2)
E9. exclusiveGateway (tanpa label) (di dalam E2)
E10. startEvent (tanpa label) (di dalam E2)
E11. exclusiveGateway (tanpa label) (di dalam E2)
E12. exclusiveGateway (tanpa label) (di dalam E2)
E13. exclusiveGateway (tanpa label) (di dalam E2)
E14. endEvent (tanpa label) (di dalam E2)
E15. task "Receive rejection" (di dalam E2)
E16. task "Fill in online form of application" (di dalam E2)
E17. task "Send german application" (di dalam E2)
E18. participant "University"
E19. lane "Administration Office" (di dalam E18)
E20. task "Send rejection" (di dalam E19)
E21. exclusiveGateway (tanpa label) (di dalam E19)
E22. task "Precheck of documents" (di dalam E19)
E23. task "Checking for completeness" (di dalam E19)
E24. exclusiveGateway "Complete?" (di dalam E19)
E25. exclusiveGateway (tanpa label) (di dalam E19)
E26. task "Send commitment" (di dalam E19)
E27. intermediateCatchEvent dengan messageEventDefinition (tanpa label) (di dalam E19)
E28. startEvent (tanpa label) (di dalam E19)
E29. intermediateCatchEvent dengan messageEventDefinition (tanpa label) (di dalam E19)
E30. exclusiveGateway (tanpa label) (di dalam E19)
E31. exclusiveGateway (tanpa label) (di dalam E19)
E32. endEvent (tanpa label) (di dalam E19)
E33. lane "Admission Office" (di dalam E18)
E34. task "Checking for contentual match" (di dalam E33)
E35. exclusiveGateway (tanpa label) (di dalam E33)
E36. lane "Inernational Office" (di dalam E18)
E37. task "Checking for completeness" (di dalam E36)
E38. task "Check if has university entrance qualification" (di dalam E36)
E39. task "Check for DSH" (di dalam E36)
E40. exclusiveGateway "Complete?" (di dalam E36)
E41. exclusiveGateway (tanpa label) (di dalam E36)
E42. exclusiveGateway (tanpa label) (di dalam E36)

Hubungan:
R1. messageFlow dari E17 ke E27
R2. messageFlow dari E20 ke E15
R3. messageFlow dari E16 ke E29
R4. messageFlow dari E26 ke E5
R5. messageFlow dari E4 ke E37
R6. sequenceFlow dari E23 ke E24
R7. sequenceFlow dari E38 ke E42
R8. sequenceFlow dari E39 ke E41
R9. sequenceFlow dari E21 ke E20
R10. sequenceFlow dari E42 ke E21 "No"
R11. sequenceFlow dari E22 ke E27
R12. sequenceFlow dari E27 ke E23
R13. sequenceFlow dari E26 ke E31
R14. sequenceFlow dari E31 ke E32
R15. sequenceFlow dari E20 ke E31
R16. sequenceFlow dari E28 ke E25
R17. sequenceFlow dari E25 ke E29
R18. sequenceFlow dari E25 ke E37
R19. sequenceFlow dari E37 ke E40
R20. sequenceFlow dari E42 ke E39 "Yes"
R21. sequenceFlow dari E34 ke E35
R22. sequenceFlow dari E41 ke E30
R23. sequenceFlow dari E30 ke E26
R24. sequenceFlow dari E24 ke E34
R25. sequenceFlow dari E35 ke E21 "No"
R26. sequenceFlow dari E24 ke E21 "No"
R27. sequenceFlow dari E41 ke E21
R28. sequenceFlow dari E40 ke E21 "No"
R29. sequenceFlow dari E40 ke E38 "Yes"
R30. sequenceFlow dari E35 ke E30 "Yes"
R31. sequenceFlow dari E29 ke E22
R32. sequenceFlow dari E10 ke E7
R33. sequenceFlow dari E7 ke E9
R34. sequenceFlow dari E9 ke E3
R35. sequenceFlow dari E3 ke E4
R36. sequenceFlow dari E17 ke E11
R37. sequenceFlow dari E4 ke E11
R38. sequenceFlow dari E15 ke E13
R39. sequenceFlow dari E13 ke E14
R40. sequenceFlow dari E5 ke E6
R41. sequenceFlow dari E16 ke E17
R42. sequenceFlow dari E11 ke E8
R43. sequenceFlow dari E8 ke E12
R44. sequenceFlow dari E12 ke E5
R45. sequenceFlow dari E6 ke E13
R46. sequenceFlow dari E12 ke E15
R47. sequenceFlow dari E9 ke E16
