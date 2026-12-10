Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 15 elemen dan 14 hubungan.
Judul: Collapsed SubProcess

Elemen:
E1. task "Order Handling"
E2. endEvent dengan terminateEventDefinition (tanpa label)
E3. task "Quotation Handling"
E4. subProcess "Approve Order"
E5. userTask "Review Order"
E6. exclusiveGateway (tanpa label)
E7. parallelGateway (tanpa label)
E8. parallelGateway (tanpa label)
E9. endEvent (tanpa label)
E10. startEvent (tanpa label)
E11. userTask "Approve Customer" (di dalam E4)
E12. userTask "Approve Product" (di dalam E4)
E13. endEvent (tanpa label) (di dalam E4)
E14. startEvent (tanpa label) (di dalam E4)
E15. task "Shipping Handling"

Hubungan:
R1. sequenceFlow dari E14 ke E11
R2. sequenceFlow dari E11 ke E12
R3. sequenceFlow dari E12 ke E13
R4. sequenceFlow dari E10 ke E3
R5. sequenceFlow dari E3 ke E4
R6. sequenceFlow dari E4 ke E6
R7. sequenceFlow dari E6 ke E7 "Approved"
R8. sequenceFlow dari E7 ke E1
R9. sequenceFlow dari E7 ke E15
R10. sequenceFlow dari E1 ke E8
R11. sequenceFlow dari E15 ke E8
R12. sequenceFlow dari E8 ke E5
R13. sequenceFlow dari E5 ke E9
R14. sequenceFlow dari E6 ke E2
