Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 27 elemen dan 25 hubungan.
Judul: C.1.0

Elemen:
E1. participant "Team-Assistant"
E2. lane (tanpa label) (di dalam E1)
E3. intermediateCatchEvent dengan timerEventDefinition "7 days" (di dalam E2)
E4. endEvent (tanpa label) (di dalam E2)
E5. task "Scan Invoice" (di dalam E2)
E6. task "Archive original" (di dalam E2)
E7. task "Assign approver" (di dalam E2)
E8. eventBasedGateway (tanpa label) (di dalam E2)
E9. startEvent dengan messageEventDefinition "Invoice received" (di dalam E2)
E10. intermediateCatchEvent dengan messageEventDefinition "Approver to be assigned" (di dalam E2)
E11. task "Review and document result" (di dalam E2)
E12. intermediateCatchEvent dengan messageEventDefinition "Invoice review needed" (di dalam E2)
E13. endEvent (tanpa label) (di dalam E2)
E14. participant "Process Engine - Invoice Receipt"
E15. lane "Team Assistant" (di dalam E14)
E16. userTask "Assign Approver" (di dalam E15)
E17. userTask "Rechnung klären" (di dalam E15)
E18. exclusiveGateway "Review successful?" (di dalam E15)
E19. startEvent dengan messageEventDefinition "Invoice received" (di dalam E15)
E20. endEvent "Invoice not processed" (di dalam E15)
E21. lane "Approver" (di dalam E14)
E22. userTask "Approve Invoice" (di dalam E21)
E23. exclusiveGateway "Invoice approved?" (di dalam E21)
E24. lane "Accountant" (di dalam E14)
E25. userTask "Prepare Bank Transfer" (di dalam E24)
E26. serviceTask "Archive Invoice" (di dalam E24)
E27. endEvent "Invoice processed" (di dalam E24)

Hubungan:
R1. messageFlow dari E11 ke E17
R2. messageFlow dari E7 ke E16
R3. messageFlow dari E5 ke E19
R4. messageFlow dari E16 ke E10
R5. messageFlow dari E17 ke E12
R6. sequenceFlow dari E8 ke E3
R7. sequenceFlow dari E6 ke E10
R8. sequenceFlow dari E10 ke E7
R9. sequenceFlow dari E5 ke E6
R10. sequenceFlow dari E8 ke E12
R11. sequenceFlow dari E11 ke E13
R12. sequenceFlow dari E12 ke E11
R13. sequenceFlow dari E3 ke E4
R14. sequenceFlow dari E7 ke E8
R15. sequenceFlow dari E9 ke E5
R16. sequenceFlow dari E23 ke E25 "yes"
R17. sequenceFlow dari E23 ke E17 "no"
R18. sequenceFlow dari E18 ke E22 "yes"
R19. sequenceFlow dari E18 ke E20 "no"
R20. sequenceFlow dari E22 ke E23
R21. sequenceFlow dari E17 ke E18
R22. sequenceFlow dari E16 ke E22
R23. sequenceFlow dari E25 ke E26
R24. sequenceFlow dari E26 ke E27
R25. sequenceFlow dari E19 ke E16
