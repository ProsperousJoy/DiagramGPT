Draw the following BPMN diagram in BPMN 2.0 XML. It has 23 elements and 26 relationships.
Title: R_j01

Elements:
E1. textAnnotation "Assumption: The process can not be done if the machine is not connected"
E2. serviceTask "Report Repair and Service center"
E3. serviceTask "Check connection"
E4. serviceTask "Collect information from machine"
E5. serviceTask "Calculate OEE"
E6. serviceTask "Represent the result"
E7. userTask "Keep going"
E8. exclusiveGateway "Is the machine connected?"
E9. exclusiveGateway (no label)
E10. exclusiveGateway "Is OEE is bellower than a certain percentage?"
E11. exclusiveGateway (no label)
E12. startEvent "OEE check"
E13. endEvent "End"
E14. parallelGateway (no label)
E15. textAnnotation "Assumption: The machine connection should be checked"
E16. exclusiveGateway (no label)
E17. userTask "Notify the Repair and Service center"
E18. userTask "Stop the machine"
E19. serviceTask "Send engineer an email"
E20. exclusiveGateway "Has any engineer responded?"
E21. parallelGateway (no label)
E22. userTask "Do the diagnosis/repair"
E23. serviceTask "Restart the machine"

Relationships:
R1. sequenceFlow from E12 to E3
R2. sequenceFlow from E3 to E8
R3. sequenceFlow from E8 to E2 "No"
R4. sequenceFlow from E4 to E5
R5. sequenceFlow from E10 to E7 "No"
R6. sequenceFlow from E9 to E4
R7. sequenceFlow from E8 to E9
R8. sequenceFlow from E5 to E6
R9. sequenceFlow from E16 to E19
R10. sequenceFlow from E19 to E20
R11. sequenceFlow from E17 to E16
R12. sequenceFlow from E21 to E22
R13. sequenceFlow from E10 to E14
R14. sequenceFlow from E6 to E10
R15. sequenceFlow from E20 to E17 "No"
R16. sequenceFlow from E20 to E21
R17. sequenceFlow from E14 to E18
R18. sequenceFlow from E14 to E16
R19. sequenceFlow from E18 to E21
R20. sequenceFlow from E7 to E11
R21. sequenceFlow from E11 to E13
R22. sequenceFlow from E22 to E23
R23. sequenceFlow from E23 to E9
R24. sequenceFlow from E2 to E11
R25. association from E15 to E3
R26. association from E1 to E2
