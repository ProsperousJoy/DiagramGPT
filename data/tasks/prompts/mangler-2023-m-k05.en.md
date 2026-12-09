Draw the following BPMN diagram in BPMN 2.0 XML. It has 27 elements and 30 relationships.
Title: M_k05

Elements:
E1. participant "Customer"
E2. lane (no label) (inside E1)
E3. manualTask "Hire building company" (inside E2)
E4. userTask "Refine requirements" (inside E2)
E5. serviceTask "Report for builing permit" (inside E2)
E6. exclusiveGateway (no label) (inside E2)
E7. exclusiveGateway (no label) (inside E2)
E8. manualTask "Call friends" (inside E2)
E9. exclusiveGateway "Affordable?" (inside E2)
E10. exclusiveGateway (no label) (inside E2)
E11. userTask "Collect requirements" (inside E2)
E12. userTask "Send requirements" (inside E2)
E13. serviceTask "Check feasibility" (inside E2)
E14. userTask "Create order list" (inside E2)
E15. userTask "Place order" (inside E2)
E16. serviceTask "Calculate effort" (inside E2)
E17. exclusiveGateway "Draft sufficient?" (inside E2)
E18. exclusiveGateway "Subject to approval?" (inside E2)
E19. startEvent "wish to build a house" (inside E2)
E20. intermediateCatchEvent with messageEventDefinition "draft received" (inside E2)
E21. manualTask "Build house" (inside E2)
E22. parallelGateway (no label) (inside E2)
E23. parallelGateway (no label) (inside E2)
E24. intermediateCatchEvent with messageEventDefinition "Get order" (inside E2)
E25. endEvent "finished house" (inside E2)
E26. participant "Architect"
E27. participant "Amadon"

Relationships:
R1. messageFlow from E12 to E26
R2. messageFlow from E26 to E20
R3. messageFlow from E27 to E24
R4. messageFlow from E15 to E27
R5. sequenceFlow from E19 to E11
R6. sequenceFlow from E12 to E20
R7. sequenceFlow from E14 to E15
R8. sequenceFlow from E22 to E24
R9. sequenceFlow from E10 to E23
R10. sequenceFlow from E23 to E21
R11. sequenceFlow from E22 to E9
R12. sequenceFlow from E3 to E10
R13. sequenceFlow from E20 to E13
R14. sequenceFlow from E4 to E6
R15. sequenceFlow from E6 to E12
R16. sequenceFlow from E11 to E6
R17. sequenceFlow from E24 to E23
R18. sequenceFlow from E18 to E5 "Yes"
R19. sequenceFlow from E17 to E18 "Yes"
R20. sequenceFlow from E17 to E4 "No"
R21. sequenceFlow from E5 to E7
R22. sequenceFlow from E18 to E7 "No"
R23. sequenceFlow from E7 to E14
R24. sequenceFlow from E15 to E16
R25. sequenceFlow from E16 to E22
R26. sequenceFlow from E9 to E8 "No"
R27. sequenceFlow from E9 to E3 "Yes"
R28. sequenceFlow from E8 to E10
R29. sequenceFlow from E21 to E25
R30. sequenceFlow from E13 to E17
