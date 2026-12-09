Draw the following BPMN diagram in BPMN 2.0 XML. It has 24 elements and 27 relationships.
Title: E_j01

Elements:
E1. serviceTask "Recieve potential job offer"
E2. endEvent "Unemployed"
E3. manualTask "Write job application"
E4. manualTask "Send job application"
E5. manualTask "Report job application"
E6. serviceTask "Receive confirmation of application entry"
E7. manualTask "Negotiate job interview"
E8. manualTask "Start job (probation phase)"
E9. manualTask "Rate company"
E10. serviceTask "Receive feedback on interview"
E11. manualTask "Report feedback"
E12. parallelGateway (no label)
E13. exclusiveGateway "Job interview successful?"
E14. parallelGateway (no label)
E15. exclusiveGateway (no label)
E16. exclusiveGateway "Job application successful?"
E17. exclusiveGateway "Job permanent?"
E18. exclusiveGateway "Company rating above C?"
E19. exclusiveGateway (no label)
E20. startEvent "Unemployed"
E21. intermediateThrowEvent "Feedback on application received"
E22. intermediateCatchEvent with timerEventDefinition "Probation phase finished"
E23. endEvent "Application process finished"
E24. serviceTask "Receive potential job offers"

Relationships:
R1. sequenceFlow from E3 to E4
R2. sequenceFlow from E16 to E7 "yes"
R3. sequenceFlow from E7 to E13
R4. sequenceFlow from E8 to E22
R5. sequenceFlow from E13 to E8 "yes"
R6. sequenceFlow from E22 to E9
R7. sequenceFlow from E9 to E10
R8. sequenceFlow from E10 to E11
R9. sequenceFlow from E11 to E14
R10. sequenceFlow from E17 to E18 "yes"
R11. sequenceFlow from E20 to E15
R12. sequenceFlow from E4 to E5
R13. sequenceFlow from E5 to E12
R14. sequenceFlow from E12 to E1
R15. sequenceFlow from E14 to E17
R16. sequenceFlow from E1 to E14
R17. sequenceFlow from E18 to E19 "yes"
R18. sequenceFlow from E18 to E24 "no"
R19. sequenceFlow from E6 to E21
R20. sequenceFlow from E21 to E16
R21. sequenceFlow from E12 to E6
R22. sequenceFlow from E15 to E3
R23. sequenceFlow from E16 to E15 "no"
R24. sequenceFlow from E13 to E15 "no"
R25. sequenceFlow from E19 to E23
R26. sequenceFlow from E24 to E19
R27. sequenceFlow from E17 to E2 "no"
