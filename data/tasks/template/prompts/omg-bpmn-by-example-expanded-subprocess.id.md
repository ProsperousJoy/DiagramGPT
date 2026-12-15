Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 15 elemen dan 14 hubungan.
Judul: Expanded SubProcess

Elemen:
E1. task "Order Handling"
E2. subProcess "Approver Order"
E3. endEvent dengan terminateEventDefinition (tanpa label)
E4. task "Quotation Handling"
E5. userTask "Approve Customer" (di dalam E2)
E6. userTask "Approve Product" (di dalam E2)
E7. userTask "Review Order"
E8. exclusiveGateway (tanpa label)
E9. parallelGateway (tanpa label)
E10. parallelGateway (tanpa label)
E11. endEvent (tanpa label) (di dalam E2)
E12. endEvent (tanpa label)
E13. startEvent (tanpa label)
E14. startEvent (tanpa label) (di dalam E2)
E15. task "Shipping Handling"

Hubungan:
R1. sequenceFlow dari E14 ke E5
R2. sequenceFlow dari E5 ke E6
R3. sequenceFlow dari E6 ke E11
R4. sequenceFlow dari E13 ke E4
R5. sequenceFlow dari E4 ke E2
R6. sequenceFlow dari E2 ke E8
R7. sequenceFlow dari E8 ke E9 "Approved"
R8. sequenceFlow dari E9 ke E1
R9. sequenceFlow dari E9 ke E15
R10. sequenceFlow dari E1 ke E10
R11. sequenceFlow dari E15 ke E10
R12. sequenceFlow dari E10 ke E7
R13. sequenceFlow dari E7 ke E12
R14. sequenceFlow dari E8 ke E3
