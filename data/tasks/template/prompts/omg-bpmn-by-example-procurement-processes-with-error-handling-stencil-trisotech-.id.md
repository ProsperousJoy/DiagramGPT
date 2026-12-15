Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 28 elemen dan 24 hubungan.
Judul: Procurement Processes with Error Handling - Stencil Trisotech 3 pages

Elemen:
E1. task "Check availability"
E2. task "Ship article"
E3. subProcess "Financial settlement"
E4. exclusiveGateway "Article available"
E5. endEvent "Payment received"
E6. startEvent dengan messageEventDefinition "Order received"
E7. task "Order from supplier"
E8. intermediateCatchEvent dengan messageEventDefinition "article received"
E9. endEvent "Article procured"
E10. callActivity "Procurement"
E11. callActivity "Procurement"
E12. startEvent dengan conditionalEventDefinition "Stock level below minimum"
E13. endEvent "Article procured"
E14. boundaryEvent dengan errorEventDefinition "undeliverable" (di dalam E10)
E15. boundaryEvent dengan escalationEventDefinition, cancelActivity=false "Late delivery" (di dalam E10)
E16. task "Check availability with supplier"
E17. boundaryEvent dengan errorEventDefinition "undeliverable" (di dalam E11)
E18. exclusiveGateway "Deliverable?"
E19. intermediateThrowEvent dengan escalationEventDefinition "Late delivery"
E20. startEvent (tanpa label)
E21. task "Inform customer"
E22. endEvent "Customer informed"
E23. task "Remove article from catalogue"
E24. endEvent "Article removed"
E25. endEvent dengan errorEventDefinition "undeliverable"
E26. task "Inform customer"
E27. task "Remove article from calatogue"
E28. endEvent "Article removed"

Hubungan:
R1. sequenceFlow dari E6 ke E1
R2. sequenceFlow dari E1 ke E4
R3. sequenceFlow dari E4 ke E10 "no"
R4. sequenceFlow dari E4 ke E2 "yes"
R5. sequenceFlow dari E10 ke E2
R6. sequenceFlow dari E15 ke E21
R7. sequenceFlow dari E21 ke E22
R8. sequenceFlow dari E2 ke E3
R9. sequenceFlow dari E3 ke E5
R10. sequenceFlow dari E14 ke E26
R11. sequenceFlow dari E26 ke E27
R12. sequenceFlow dari E27 ke E28
R13. sequenceFlow dari E20 ke E16
R14. sequenceFlow dari E16 ke E18
R15. sequenceFlow dari E18 ke E19 "> 2 days"
R16. sequenceFlow dari E18 ke E7 "< = 2 days"
R17. sequenceFlow dari E19 ke E7
R18. sequenceFlow dari E18 ke E25 "no"
R19. sequenceFlow dari E8 ke E9
R20. sequenceFlow dari E7 ke E8
R21. sequenceFlow dari E12 ke E11
R22. sequenceFlow dari E11 ke E13
R23. sequenceFlow dari E17 ke E23
R24. sequenceFlow dari E23 ke E24
