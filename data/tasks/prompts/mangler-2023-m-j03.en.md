Draw the following BPMN diagram in BPMN 2.0 XML. It has 29 elements and 33 relationships.
Title: M_j03

Elements:
E1. manualTask "Select required part"
E2. manualTask "Query webshops for part"
E3. manualTask "Find out delivery details"
E4. manualTask "Save details in list"
E5. serviceTask "Compare prices"
E6. manualTask "Order parts"
E7. manualTask "Update stock"
E8. serviceTask "Generate list of parts with cheapest price"
E9. manualTask "Build item"
E10. manualTask "Check order status"
E11. manualTask "Check quantity of parts"
E12. serviceTask "Compare prices"
E13. manualTask "Order cheapest part"
E14. exclusiveGateway (no label)
E15. exclusiveGateway "All required parts covered?"
E16. exclusiveGateway "part already ordered?"
E17. parallelGateway (no label)
E18. exclusiveGateway (no label)
E19. exclusiveGateway "Part missing?"
E20. parallelGateway (no label)
E21. exclusiveGateway "Quantity?"
E22. exclusiveGateway (no label)
E23. startEvent "Contract Project"
E24. intermediateCatchEvent with signalEventDefinition "Part arrived"
E25. manualTask "Close contract project"
E26. serviceTask "Compare delivery time"
E27. manualTask "Order fastest part"
E28. manualTask "Update accounting"
E29. endEvent "contract finished"

Relationships:
R1. sequenceFlow from E2 to E3
R2. sequenceFlow from E3 to E4
R3. sequenceFlow from E23 to E14
R4. sequenceFlow from E1 to E2
R5. sequenceFlow from E8 to E6
R6. sequenceFlow from E5 to E15
R7. sequenceFlow from E14 to E1
R8. sequenceFlow from E6 to E18
R9. sequenceFlow from E4 to E5
R10. sequenceFlow from E10 to E16
R11. sequenceFlow from E25 to E29
R12. sequenceFlow from E9 to E19
R13. sequenceFlow from E7 to E17
R14. sequenceFlow from E11 to E21
R15. sequenceFlow from E26 to E27
R16. sequenceFlow from E12 to E13
R17. sequenceFlow from E13 to E22
R18. sequenceFlow from E27 to E22
R19. sequenceFlow from E24 to E20
R20. sequenceFlow from E16 to E11 "no"
R21. sequenceFlow from E20 to E7
R22. sequenceFlow from E17 to E9
R23. sequenceFlow from E15 to E14 "no"
R24. sequenceFlow from E15 to E8 "yes"
R25. sequenceFlow from E20 to E28
R26. sequenceFlow from E28 to E17
R27. sequenceFlow from E21 to E26 "Below 3"
R28. sequenceFlow from E18 to E24
R29. sequenceFlow from E19 to E10 "yes"
R30. sequenceFlow from E21 to E12 "Below 5 and above 3"
R31. sequenceFlow from E19 to E25 "no"
R32. sequenceFlow from E16 to E18 "yes"
R33. sequenceFlow from E22 to E18
