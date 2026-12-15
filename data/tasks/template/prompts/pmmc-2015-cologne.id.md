Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 33 elemen dan 35 hubungan.
Judul: Cologne

Elemen:
E1. participant "Applicant"
E2. lane (tanpa label) (di dalam E1)
E3. task "Take aptitude test" (di dalam E2)
E4. task "Apply online" (di dalam E2)
E5. task "Send online protocäl" (di dalam E2)
E6. task "Send documents by post" (di dalam E2)
E7. task "Wait for results" (di dalam E2)
E8. exclusiveGateway (tanpa label) (di dalam E2)
E9. parallelGateway (tanpa label) (di dalam E2)
E10. parallelGateway (tanpa label) (di dalam E2)
E11. exclusiveGateway (tanpa label) (di dalam E2)
E12. eventBasedGateway (tanpa label) (di dalam E2)
E13. exclusiveGateway (tanpa label) (di dalam E2)
E14. startEvent (tanpa label) (di dalam E2)
E15. intermediateCatchEvent dengan messageEventDefinition "Rejected" (di dalam E2)
E16. endEvent (tanpa label) (di dalam E2)
E17. task "Pay for aptitude test" (di dalam E2)
E18. intermediateCatchEvent dengan messageEventDefinition "Accepted" (di dalam E2)
E19. participant "University of Cologne"
E20. lane (tanpa label) (di dalam E19)
E21. task "Invite to an aptitude test" (di dalam E20)
E22. task "Send letter of acceptance" (di dalam E20)
E23. task "Check documents" (di dalam E20)
E24. task "Evaluate" (di dalam E20)
E25. task "Rank students according to GPA and the test results" (di dalam E20)
E26. exclusiveGateway (tanpa label) (di dalam E20)
E27. exclusiveGateway (tanpa label) (di dalam E20)
E28. exclusiveGateway (tanpa label) (di dalam E20)
E29. exclusiveGateway (tanpa label) (di dalam E20)
E30. endEvent (tanpa label) (di dalam E20)
E31. startEvent dengan messageEventDefinition "Documents received" (di dalam E20)
E32. task "Keep in the applicant pool" (di dalam E20)
E33. task "Send letter of rejection" (di dalam E20)

Hubungan:
R1. messageFlow dari E22 ke E18
R2. messageFlow dari E33 ke E15
R3. messageFlow dari E6 ke E31
R4. sequenceFlow dari E14 ke E4
R5. sequenceFlow dari E4 ke E5
R6. sequenceFlow dari E5 ke E6
R7. sequenceFlow dari E9 ke E3
R8. sequenceFlow dari E9 ke E17
R9. sequenceFlow dari E3 ke E10
R10. sequenceFlow dari E17 ke E10
R11. sequenceFlow dari E6 ke E8
R12. sequenceFlow dari E8 ke E9
R13. sequenceFlow dari E10 ke E11
R14. sequenceFlow dari E8 ke E11
R15. sequenceFlow dari E11 ke E7
R16. sequenceFlow dari E7 ke E12
R17. sequenceFlow dari E12 ke E18
R18. sequenceFlow dari E12 ke E15
R19. sequenceFlow dari E18 ke E13
R20. sequenceFlow dari E15 ke E13
R21. sequenceFlow dari E13 ke E16
R22. sequenceFlow dari E27 ke E32
R23. sequenceFlow dari E27 ke E21
R24. sequenceFlow dari E32 ke E28
R25. sequenceFlow dari E23 ke E24
R26. sequenceFlow dari E24 ke E27
R27. sequenceFlow dari E25 ke E29
R28. sequenceFlow dari E29 ke E33
R29. sequenceFlow dari E33 ke E26
R30. sequenceFlow dari E26 ke E30
R31. sequenceFlow dari E31 ke E23
R32. sequenceFlow dari E21 ke E28
R33. sequenceFlow dari E28 ke E25
R34. sequenceFlow dari E29 ke E22
R35. sequenceFlow dari E22 ke E26
