Draw the following BPMN diagram in BPMN 2.0 XML. It has 20 elements and 23 relationships.
Title: R_j02

Elements:
E1. serviceTask "Print error codes"
E2. serviceTask "Clear error codes"
E3. userTask "Shut down machine"
E4. endEvent "Inspection completed"
E5. parallelGateway (no label)
E6. manualTask "Visual inspection"
E7. parallelGateway (no label)
E8. exclusiveGateway "Machine faulty?"
E9. exclusiveGateway "Repair profitable?"
E10. userTask "Turn off testing device"
E11. userTask "Choose configuration"
E12. userTask "Repair machine"
E13. exclusiveGateway (no label)
E14. exclusiveGateway "Error exists?"
E15. exclusiveGateway (no label)
E16. startEvent "Testing device connected"
E17. userTask "Perform test run"
E18. serviceTask "Read error codes"
E19. userTask "Write final report"
E20. exclusiveGateway (no label)

Relationships:
R1. sequenceFlow from E16 to E11
R2. sequenceFlow from E1 to E5
R3. sequenceFlow from E5 to E6
R4. sequenceFlow from E5 to E2
R5. sequenceFlow from E6 to E7
R6. sequenceFlow from E2 to E7
R7. sequenceFlow from E17 to E18
R8. sequenceFlow from E18 to E14
R9. sequenceFlow from E7 to E8
R10. sequenceFlow from E10 to E4
R11. sequenceFlow from E13 to E17
R12. sequenceFlow from E19 to E10
R13. sequenceFlow from E12 to E15
R14. sequenceFlow from E3 to E15
R15. sequenceFlow from E15 to E20
R16. sequenceFlow from E20 to E19
R17. sequenceFlow from E11 to E13
R18. sequenceFlow from E14 to E1 "Yes"
R19. sequenceFlow from E8 to E13 "No"
R20. sequenceFlow from E8 to E9 "Yes"
R21. sequenceFlow from E9 to E12 "Yes"
R22. sequenceFlow from E9 to E3 "No"
R23. sequenceFlow from E14 to E20 "No"
