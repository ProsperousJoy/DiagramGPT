Draw the following BPMN diagram in BPMN 2.0 XML. It has 28 elements and 31 relationships.
Title: G_g01

Elements:
E1. dataObjectReference "List of Games"
E2. userTask "Select Games"
E3. serviceTask "Download is started automatically"
E4. userTask "Prepare Games"
E5. manualTask "Start party"
E6. endEvent (no label)
E7. exclusiveGateway "All games available?"
E8. exclusiveGateway (no label)
E9. intermediateCatchEvent with messageEventDefinition "Receive list of games"
E10. userTask "Prepare Games"
E11. manualTask "Choose amount"
E12. parallelGateway (no label)
E13. parallelGateway (no label)
E14. exclusiveGateway "enough beer?"
E15. intermediateThrowEvent with messageEventDefinition "Request beer supply"
E16. intermediateCatchEvent with messageEventDefinition "Receive Answer"
E17. startEvent with messageEventDefinition "Send invitation"
E18. manualTask "Select beer"
E19. serviceTask "Price is calculated"
E20. manualTask "Start party"
E21. exclusiveGateway (no label)
E22. exclusiveGateway (no label)
E23. endEvent (no label)
E24. serviceTask "Appointment is set automatically"
E25. exclusiveGateway ">= 8 Friends available?"
E26. intermediateThrowEvent with messageEventDefinition "Suggest appointment"
E27. intermediateCatchEvent with messageEventDefinition "receive answer"
E28. manualTask "Choose amount"

Relationships:
R1. sequenceFlow from E12 to E26
R2. sequenceFlow from E3 to E4
R3. sequenceFlow from E4 to E8
R4. sequenceFlow from E25 to E26 "no"
R5. sequenceFlow from E25 to E24 "yes"
R6. sequenceFlow from E24 to E13
R7. sequenceFlow from E8 to E13
R8. sequenceFlow from E7 to E10 "yes"
R9. sequenceFlow from E14 to E5 "yes"
R10. sequenceFlow from E14 to E18 "no"
R11. sequenceFlow from E5 to E6
R12. sequenceFlow from E20 to E23
R13. sequenceFlow from E18 to E21
R14. sequenceFlow from E28 to E22
R15. sequenceFlow from E11 to E22
R16. sequenceFlow from E22 to E19
R17. sequenceFlow from E26 to E27
R18. sequenceFlow from E27 to E25
R19. sequenceFlow from E16 to E14
R20. sequenceFlow from E13 to E15
R21. sequenceFlow from E15 to E16
R22. sequenceFlow from E10 to E8
R23. sequenceFlow from E7 to E2 "no"
R24. sequenceFlow from E2 to E3
R25. sequenceFlow from E21 to E28 "Ottakringer"
R26. sequenceFlow from E21 to E11 "Gösser"
R27. sequenceFlow from E17 to E12
R28. sequenceFlow from E12 to E9
R29. sequenceFlow from E9 to E7
R30. sequenceFlow from E19 to E20
R31. association from E1 to E9
