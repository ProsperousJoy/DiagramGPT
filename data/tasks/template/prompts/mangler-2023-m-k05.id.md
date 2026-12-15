Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 27 elemen dan 30 hubungan.
Judul: M_k05

Elemen:
E1. participant "Customer"
E2. lane (tanpa label) (di dalam E1)
E3. manualTask "Hire building company" (di dalam E2)
E4. userTask "Refine requirements" (di dalam E2)
E5. serviceTask "Report for builing permit" (di dalam E2)
E6. exclusiveGateway (tanpa label) (di dalam E2)
E7. exclusiveGateway (tanpa label) (di dalam E2)
E8. manualTask "Call friends" (di dalam E2)
E9. exclusiveGateway "Affordable?" (di dalam E2)
E10. exclusiveGateway (tanpa label) (di dalam E2)
E11. userTask "Collect requirements" (di dalam E2)
E12. userTask "Send requirements" (di dalam E2)
E13. serviceTask "Check feasibility" (di dalam E2)
E14. userTask "Create order list" (di dalam E2)
E15. userTask "Place order" (di dalam E2)
E16. serviceTask "Calculate effort" (di dalam E2)
E17. exclusiveGateway "Draft sufficient?" (di dalam E2)
E18. exclusiveGateway "Subject to approval?" (di dalam E2)
E19. startEvent "wish to build a house" (di dalam E2)
E20. intermediateCatchEvent dengan messageEventDefinition "draft received" (di dalam E2)
E21. manualTask "Build house" (di dalam E2)
E22. parallelGateway (tanpa label) (di dalam E2)
E23. parallelGateway (tanpa label) (di dalam E2)
E24. intermediateCatchEvent dengan messageEventDefinition "Get order" (di dalam E2)
E25. endEvent "finished house" (di dalam E2)
E26. participant "Architect"
E27. participant "Amadon"

Hubungan:
R1. messageFlow dari E12 ke E26
R2. messageFlow dari E26 ke E20
R3. messageFlow dari E27 ke E24
R4. messageFlow dari E15 ke E27
R5. sequenceFlow dari E19 ke E11
R6. sequenceFlow dari E12 ke E20
R7. sequenceFlow dari E14 ke E15
R8. sequenceFlow dari E22 ke E24
R9. sequenceFlow dari E10 ke E23
R10. sequenceFlow dari E23 ke E21
R11. sequenceFlow dari E22 ke E9
R12. sequenceFlow dari E3 ke E10
R13. sequenceFlow dari E20 ke E13
R14. sequenceFlow dari E4 ke E6
R15. sequenceFlow dari E6 ke E12
R16. sequenceFlow dari E11 ke E6
R17. sequenceFlow dari E24 ke E23
R18. sequenceFlow dari E18 ke E5 "Yes"
R19. sequenceFlow dari E17 ke E18 "Yes"
R20. sequenceFlow dari E17 ke E4 "No"
R21. sequenceFlow dari E5 ke E7
R22. sequenceFlow dari E18 ke E7 "No"
R23. sequenceFlow dari E7 ke E14
R24. sequenceFlow dari E15 ke E16
R25. sequenceFlow dari E16 ke E22
R26. sequenceFlow dari E9 ke E8 "No"
R27. sequenceFlow dari E9 ke E3 "Yes"
R28. sequenceFlow dari E8 ke E10
R29. sequenceFlow dari E21 ke E25
R30. sequenceFlow dari E13 ke E17
