Draw the following BPMN diagram in BPMN 2.0 XML. It has 28 elements and 32 relationships.
Title: M_g02

Elements:
E1. textAnnotation "Assumption: The customer registration should be checked"
E2. sendTask "Send customer the bill"
E3. serviceTask "Check registration"
E4. userTask "Develop basic design"
E5. userTask "Order lego brick sets"
E6. userTask "Sort parts into containers"
E7. serviceTask "Check the subcomponent"
E8. userTask "Assemble machine"
E9. exclusiveGateway "Is Registered?"
E10. exclusiveGateway (no label)
E11. exclusiveGateway "Is more subcomponents needed?"
E12. parallelGateway (no label)
E13. parallelGateway (no label)
E14. startEvent "Custom machine building"
E15. endEvent "End"
E16. userTask "Deliver customer the machine package"
E17. serviceTask "Report Manufacturing company"
E18. textAnnotation "Assumption: The request can not be done if the customer is not registered"
E19. textAnnotation "Assumption: If it needs more subcomponent it means more part would be also needed!!"
E20. userTask "Test subcomponent"
E21. userTask "Build subcomponent"
E22. serviceTask "Check the parts"
E23. exclusiveGateway "Does it passed the test?"
E24. exclusiveGateway (no label)
E25. exclusiveGateway "Is more parts needed?"
E26. exclusiveGateway (no label)
E27. userTask "Reorder individual parts"
E28. userTask "Redesign subcomponent"

Relationships:
R1. sequenceFlow from E22 to E25
R2. sequenceFlow from E5 to E6
R3. sequenceFlow from E6 to E10
R4. sequenceFlow from E26 to E22
R5. sequenceFlow from E14 to E3
R6. sequenceFlow from E4 to E5
R7. sequenceFlow from E27 to E26
R8. sequenceFlow from E21 to E20
R9. sequenceFlow from E20 to E23
R10. sequenceFlow from E24 to E21
R11. sequenceFlow from E3 to E9
R12. sequenceFlow from E10 to E7
R13. sequenceFlow from E7 to E11
R14. sequenceFlow from E28 to E24
R15. sequenceFlow from E8 to E12
R16. sequenceFlow from E12 to E2
R17. sequenceFlow from E12 to E16
R18. sequenceFlow from E16 to E13
R19. sequenceFlow from E2 to E13
R20. sequenceFlow from E13 to E15
R21. sequenceFlow from E9 to E4
R22. sequenceFlow from E11 to E26
R23. sequenceFlow from E25 to E24
R24. sequenceFlow from E23 to E10
R25. sequenceFlow from E9 to E17 "No"
R26. sequenceFlow from E11 to E8 "No"
R27. sequenceFlow from E25 to E27 "Yes"
R28. sequenceFlow from E23 to E28 "No"
R29. sequenceFlow from E17 to E15
R30. association from E17 to E18
R31. association from E3 to E1
R32. association from E11 to E19
