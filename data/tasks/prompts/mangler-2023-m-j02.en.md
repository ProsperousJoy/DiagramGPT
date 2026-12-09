Draw the following BPMN diagram in BPMN 2.0 XML. It has 20 elements and 23 relationships.
Title: M_j02

Elements:
E1. manualTask "Fix problems"
E2. userTask "Design individual parts"
E3. manualTask "Renegotiate contract"
E4. userTask "Make test flight"
E5. userTask "Define requirements"
E6. serviceTask "Order parts"
E7. userTask "Assemble plane"
E8. serviceTask "Notify customer"
E9. userTask "Deliver plane"
E10. exclusiveGateway "base model?"
E11. exclusiveGateway (no label)
E12. exclusiveGateway (no label)
E13. parallelGateway (no label)
E14. parallelGateway (no label)
E15. exclusiveGateway "Test successful?"
E16. exclusiveGateway "Customer satisfied?"
E17. exclusiveGateway (no label)
E18. startEvent "Order received"
E19. endEvent "order completed"
E20. serviceTask "Create test protocol"

Relationships:
R1. sequenceFlow from E18 to E5
R2. sequenceFlow from E5 to E10
R3. sequenceFlow from E13 to E20
R4. sequenceFlow from E7 to E12
R5. sequenceFlow from E13 to E4
R6. sequenceFlow from E20 to E14
R7. sequenceFlow from E4 to E14
R8. sequenceFlow from E14 to E15
R9. sequenceFlow from E15 to E1 "No"
R10. sequenceFlow from E1 to E12
R11. sequenceFlow from E12 to E13
R12. sequenceFlow from E15 to E8 "Yes"
R13. sequenceFlow from E9 to E19
R14. sequenceFlow from E10 to E11 "Yes"
R15. sequenceFlow from E10 to E2 "No"
R16. sequenceFlow from E2 to E11
R17. sequenceFlow from E6 to E7
R18. sequenceFlow from E11 to E6
R19. sequenceFlow from E8 to E16
R20. sequenceFlow from E16 to E17 "Yes"
R21. sequenceFlow from E16 to E3 "No"
R22. sequenceFlow from E3 to E17
R23. sequenceFlow from E17 to E9
