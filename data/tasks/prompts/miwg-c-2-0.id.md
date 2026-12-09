Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 35 elemen dan 30 hubungan.
Judul: C.2.0

Elemen:
E1. participant "Credit Card Company"
E2. task "Take Payment" (di dalam E1)
E3. endEvent dengan messageEventDefinition "Send Result" (di dalam E1)
E4. startEvent dengan messageEventDefinition "Receive Credit Card Information" (di dalam E1)
E5. participant "Customer"
E6. subProcess "Checkout" (di dalam E5)
E7. exclusiveGateway "Payment accepted?" (di dalam E6)
E8. intermediateThrowEvent dengan messageEventDefinition "Send Order" (di dalam E6)
E9. endEvent (tanpa label) (di dalam E6)
E10. task "Browse Products on Amazon" (di dalam E5)
E11. task "Add Item to Cart" (di dalam E5)
E12. task "Receive items" (di dalam E5)
E13. task "Pay Order" (di dalam E6)
E14. exclusiveGateway "Done Shopping?" (di dalam E5)
E15. endEvent (tanpa label) (di dalam E5)
E16. startEvent (tanpa label) (di dalam E5)
E17. startEvent (tanpa label) (di dalam E6)
E18. exclusiveGateway "Retry?" (di dalam E6)
E19. endEvent dengan errorEventDefinition (tanpa label) (di dalam E6)
E20. boundaryEvent dengan errorEventDefinition (tanpa label) (di dalam E6)
E21. endEvent (tanpa label) (di dalam E5)
E22. participant "Amazon"
E23. lane "Picker" (di dalam E22)
E24. participant "Carrier"
E25. task "Pick items" (di dalam E23)
E26. task "Place in bin" (di dalam E23)
E27. startEvent dengan messageEventDefinition "Receive Order" (di dalam E23)
E28. task "Load Truck" (di dalam E24)
E29. task "Deliver Items" (di dalam E24)
E30. endEvent (tanpa label) (di dalam E24)
E31. startEvent dengan messageEventDefinition "Pick items" (di dalam E24)
E32. lane "Packager" (di dalam E22)
E33. task "Receive and Package items" (di dalam E32)
E34. task "Send to carrier dock" (di dalam E32)
E35. endEvent (tanpa label) (di dalam E32)

Hubungan:
R1. messageFlow dari E29 ke E12
R2. messageFlow dari E34 ke E31
R3. messageFlow dari E8 ke E27
R4. messageFlow dari E13 ke E4 "Send Credit Card Information"
R5. messageFlow dari E3 ke E13
R6. sequenceFlow dari E2 ke E3
R7. sequenceFlow dari E4 ke E2
R8. sequenceFlow dari E29 ke E30
R9. sequenceFlow dari E28 ke E29
R10. sequenceFlow dari E31 ke E28
R11. sequenceFlow dari E16 ke E10
R12. sequenceFlow dari E11 ke E14
R13. sequenceFlow dari E10 ke E11
R14. sequenceFlow dari E17 ke E13
R15. sequenceFlow dari E13 ke E7
R16. sequenceFlow dari E18 ke E13 "Yes"
R17. sequenceFlow dari E18 ke E19 "No"
R18. sequenceFlow dari E7 ke E18 "No"
R19. sequenceFlow dari E7 ke E8 "Yes"
R20. sequenceFlow dari E8 ke E9
R21. sequenceFlow dari E14 ke E6 "Yes"
R22. sequenceFlow dari E6 ke E12
R23. sequenceFlow dari E20 ke E21
R24. sequenceFlow dari E12 ke E15
R25. sequenceFlow dari E14 ke E10 "No"
R26. sequenceFlow dari E27 ke E25
R27. sequenceFlow dari E25 ke E26
R28. sequenceFlow dari E26 ke E33
R29. sequenceFlow dari E33 ke E34
R30. sequenceFlow dari E34 ke E35
