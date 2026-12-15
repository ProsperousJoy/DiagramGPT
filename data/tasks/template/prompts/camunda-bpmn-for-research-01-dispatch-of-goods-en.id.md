Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 19 elemen dan 17 hubungan.
Judul: 01-Dispatch-of-goods-en

Elemen:
E1. participant "Dispatch of goods Computer Hardware Shop"
E2. lane "Logistics" (di dalam E1)
E3. task "Insure parcel" (di dalam E2)
E4. lane "Secretary" (di dalam E1)
E5. task "Write package label" (di dalam E4)
E6. inclusiveGateway (tanpa label) (di dalam E4)
E7. inclusiveGateway (tanpa label) (di dalam E4)
E8. task "Clarify shipment method" (di dalam E4)
E9. task "Get 3 offers from logistic companies" (di dalam E4)
E10. task "Select logistic company and place order" (di dalam E4)
E11. parallelGateway (tanpa label) (di dalam E4)
E12. exclusiveGateway "Special sandling?" (di dalam E4)
E13. exclusiveGateway (tanpa label) (di dalam E4)
E14. startEvent "Ship goods" (di dalam E4)
E15. lane "Warehouse" (di dalam E1)
E16. task "Package goods" (di dalam E15)
E17. task "Prepare for picking up goods" (di dalam E15)
E18. exclusiveGateway (tanpa label) (di dalam E15)
E19. endEvent "Shipment prepared" (di dalam E15)

Hubungan:
R1. sequenceFlow dari E12 ke E6 "no"
R2. sequenceFlow dari E6 ke E3 "If insurance necessary"
R3. sequenceFlow dari E6 ke E5 "always"
R4. sequenceFlow dari E5 ke E7
R5. sequenceFlow dari E3 ke E7
R6. sequenceFlow dari E14 ke E11
R7. sequenceFlow dari E11 ke E8
R8. sequenceFlow dari E8 ke E12
R9. sequenceFlow dari E12 ke E9 "yes"
R10. sequenceFlow dari E9 ke E10
R11. sequenceFlow dari E10 ke E13
R12. sequenceFlow dari E7 ke E13
R13. sequenceFlow dari E13 ke E18
R14. sequenceFlow dari E16 ke E18
R15. sequenceFlow dari E18 ke E17
R16. sequenceFlow dari E17 ke E19
R17. sequenceFlow dari E11 ke E16
