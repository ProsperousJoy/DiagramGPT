Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 12 elemen dan 11 hubungan.
Judul: Pool

Elemen:
E1. participant "Buyer"
E2. task "Order Handling" (di dalam E1)
E3. endEvent dengan terminateEventDefinition (tanpa label) (di dalam E1)
E4. task "Quotation Handling" (di dalam E1)
E5. userTask "Approve Order" (di dalam E1)
E6. userTask "Review Order" (di dalam E1)
E7. exclusiveGateway (tanpa label) (di dalam E1)
E8. parallelGateway (tanpa label) (di dalam E1)
E9. parallelGateway (tanpa label) (di dalam E1)
E10. endEvent (tanpa label) (di dalam E1)
E11. startEvent (tanpa label) (di dalam E1)
E12. task "Shipping Handling" (di dalam E1)

Hubungan:
R1. sequenceFlow dari E11 ke E4
R2. sequenceFlow dari E4 ke E5
R3. sequenceFlow dari E5 ke E7
R4. sequenceFlow dari E7 ke E8 "Approved"
R5. sequenceFlow dari E8 ke E2
R6. sequenceFlow dari E8 ke E12
R7. sequenceFlow dari E2 ke E9
R8. sequenceFlow dari E12 ke E9
R9. sequenceFlow dari E9 ke E6
R10. sequenceFlow dari E6 ke E10
R11. sequenceFlow dari E7 ke E3
