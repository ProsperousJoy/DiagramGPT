Draw the following BPMN diagram in BPMN 2.0 XML. It has 28 elements and 24 relationships.
Title: Procurement Processes with Error Handling - Stencil Trisotech 3 pages

Elements:
E1. task "Check availability"
E2. task "Ship article"
E3. subProcess "Financial settlement"
E4. exclusiveGateway "Article available"
E5. endEvent "Payment received"
E6. startEvent with messageEventDefinition "Order received"
E7. task "Order from supplier"
E8. intermediateCatchEvent with messageEventDefinition "article received"
E9. endEvent "Article procured"
E10. callActivity "Procurement"
E11. callActivity "Procurement"
E12. startEvent with conditionalEventDefinition "Stock level below minimum"
E13. endEvent "Article procured"
E14. boundaryEvent with errorEventDefinition "undeliverable" (inside E10)
E15. boundaryEvent with escalationEventDefinition, cancelActivity=false "Late delivery" (inside E10)
E16. task "Check availability with supplier"
E17. boundaryEvent with errorEventDefinition "undeliverable" (inside E11)
E18. exclusiveGateway "Deliverable?"
E19. intermediateThrowEvent with escalationEventDefinition "Late delivery"
E20. startEvent (no label)
E21. task "Inform customer"
E22. endEvent "Customer informed"
E23. task "Remove article from catalogue"
E24. endEvent "Article removed"
E25. endEvent with errorEventDefinition "undeliverable"
E26. task "Inform customer"
E27. task "Remove article from calatogue"
E28. endEvent "Article removed"

Relationships:
R1. sequenceFlow from E6 to E1
R2. sequenceFlow from E1 to E4
R3. sequenceFlow from E4 to E10 "no"
R4. sequenceFlow from E4 to E2 "yes"
R5. sequenceFlow from E10 to E2
R6. sequenceFlow from E15 to E21
R7. sequenceFlow from E21 to E22
R8. sequenceFlow from E2 to E3
R9. sequenceFlow from E3 to E5
R10. sequenceFlow from E14 to E26
R11. sequenceFlow from E26 to E27
R12. sequenceFlow from E27 to E28
R13. sequenceFlow from E20 to E16
R14. sequenceFlow from E16 to E18
R15. sequenceFlow from E18 to E19 "> 2 days"
R16. sequenceFlow from E18 to E7 "< = 2 days"
R17. sequenceFlow from E19 to E7
R18. sequenceFlow from E18 to E25 "no"
R19. sequenceFlow from E8 to E9
R20. sequenceFlow from E7 to E8
R21. sequenceFlow from E12 to E11
R22. sequenceFlow from E11 to E13
R23. sequenceFlow from E17 to E23
R24. sequenceFlow from E23 to E24
