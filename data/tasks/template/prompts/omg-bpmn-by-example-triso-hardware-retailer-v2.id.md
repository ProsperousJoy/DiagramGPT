Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 21 elemen dan 19 hubungan.
Judul: triso - Hardware Retailer v2

Elemen:
E1. participant "Hardware Retailer"
E2. lane "Logistics Manager" (di dalam E1)
E3. task "Take out extra insurance" (di dalam E2)
E4. lane "Clerk" (di dalam E1)
E5. task "Check if extra insurance is necessary" (di dalam E4)
E6. task "Fill in a Post label" (di dalam E4)
E7. inclusiveGateway (tanpa label) (di dalam E4)
E8. inclusiveGateway (tanpa label) (di dalam E4)
E9. task "Decide if normal post or special shipment" (di dalam E4)
E10. task "Request quotes from carriers" (di dalam E4)
E11. task "Assign a carrier & prepare paperwork" (di dalam E4)
E12. parallelGateway (tanpa label) (di dalam E4)
E13. exclusiveGateway "Mode of delivery" (di dalam E4)
E14. exclusiveGateway (tanpa label) (di dalam E4)
E15. startEvent "Goods to ship" (di dalam E4)
E16. lane "Warehouse Worker" (di dalam E1)
E17. task "Package goods" (di dalam E16)
E18. task "Add paperwork and move package to pick area" (di dalam E16)
E19. parallelGateway (tanpa label) (di dalam E16)
E20. endEvent "Goods available for pick" (di dalam E16)
E21. textAnnotation "Insurance is included in carrier service" (di dalam E1)

Hubungan:
R1. sequenceFlow dari E15 ke E12
R2. sequenceFlow dari E12 ke E9
R3. sequenceFlow dari E9 ke E13
R4. sequenceFlow dari E13 ke E10 "Special Carrier"
R5. sequenceFlow dari E13 ke E5 "Normal Post"
R6. sequenceFlow dari E5 ke E7
R7. sequenceFlow dari E7 ke E3 "extra insurance required"
R8. sequenceFlow dari E7 ke E6 "Always"
R9. sequenceFlow dari E6 ke E8
R10. sequenceFlow dari E3 ke E8
R11. sequenceFlow dari E8 ke E14
R12. sequenceFlow dari E10 ke E11
R13. sequenceFlow dari E11 ke E14
R14. sequenceFlow dari E14 ke E19
R15. sequenceFlow dari E17 ke E19
R16. sequenceFlow dari E19 ke E18
R17. sequenceFlow dari E18 ke E20
R18. sequenceFlow dari E12 ke E17
R19. association dari R4 ke E21
