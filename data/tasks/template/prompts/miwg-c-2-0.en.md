Draw the following BPMN diagram in BPMN 2.0 XML. It has 35 elements and 30 relationships.
Title: C.2.0

Elements:
E1. participant "Credit Card Company"
E2. task "Take Payment" (inside E1)
E3. endEvent with messageEventDefinition "Send Result" (inside E1)
E4. startEvent with messageEventDefinition "Receive Credit Card Information" (inside E1)
E5. participant "Customer"
E6. subProcess "Checkout" (inside E5)
E7. exclusiveGateway "Payment accepted?" (inside E6)
E8. intermediateThrowEvent with messageEventDefinition "Send Order" (inside E6)
E9. endEvent (no label) (inside E6)
E10. task "Browse Products on Amazon" (inside E5)
E11. task "Add Item to Cart" (inside E5)
E12. task "Receive items" (inside E5)
E13. task "Pay Order" (inside E6)
E14. exclusiveGateway "Done Shopping?" (inside E5)
E15. endEvent (no label) (inside E5)
E16. startEvent (no label) (inside E5)
E17. startEvent (no label) (inside E6)
E18. exclusiveGateway "Retry?" (inside E6)
E19. endEvent with errorEventDefinition (no label) (inside E6)
E20. boundaryEvent with errorEventDefinition (no label) (inside E6)
E21. endEvent (no label) (inside E5)
E22. participant "Amazon"
E23. lane "Picker" (inside E22)
E24. participant "Carrier"
E25. task "Pick items" (inside E23)
E26. task "Place in bin" (inside E23)
E27. startEvent with messageEventDefinition "Receive Order" (inside E23)
E28. task "Load Truck" (inside E24)
E29. task "Deliver Items" (inside E24)
E30. endEvent (no label) (inside E24)
E31. startEvent with messageEventDefinition "Pick items" (inside E24)
E32. lane "Packager" (inside E22)
E33. task "Receive and Package items" (inside E32)
E34. task "Send to carrier dock" (inside E32)
E35. endEvent (no label) (inside E32)

Relationships:
R1. messageFlow from E29 to E12
R2. messageFlow from E34 to E31
R3. messageFlow from E8 to E27
R4. messageFlow from E13 to E4 "Send Credit Card Information"
R5. messageFlow from E3 to E13
R6. sequenceFlow from E2 to E3
R7. sequenceFlow from E4 to E2
R8. sequenceFlow from E29 to E30
R9. sequenceFlow from E28 to E29
R10. sequenceFlow from E31 to E28
R11. sequenceFlow from E16 to E10
R12. sequenceFlow from E11 to E14
R13. sequenceFlow from E10 to E11
R14. sequenceFlow from E17 to E13
R15. sequenceFlow from E13 to E7
R16. sequenceFlow from E18 to E13 "Yes"
R17. sequenceFlow from E18 to E19 "No"
R18. sequenceFlow from E7 to E18 "No"
R19. sequenceFlow from E7 to E8 "Yes"
R20. sequenceFlow from E8 to E9
R21. sequenceFlow from E14 to E6 "Yes"
R22. sequenceFlow from E6 to E12
R23. sequenceFlow from E20 to E21
R24. sequenceFlow from E12 to E15
R25. sequenceFlow from E14 to E10 "No"
R26. sequenceFlow from E27 to E25
R27. sequenceFlow from E25 to E26
R28. sequenceFlow from E26 to E33
R29. sequenceFlow from E33 to E34
R30. sequenceFlow from E34 to E35
