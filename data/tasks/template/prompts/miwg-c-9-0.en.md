Draw the following BPMN diagram in BPMN 2.0 XML. It has 26 elements and 21 relationships.
Title: C.9.0

Elements:
E1. participant "Customer Onboarding"
E2. serviceTask "Get credit score" (inside E1)
E3. businessRuleTask "Check application automatically" (inside E1)
E4. serviceTask "Deliver confirmation" (inside E1)
E5. serviceTask "Send confirmation" (inside E1)
E6. exclusiveGateway "Risk?" (inside E1)
E7. startEvent "Application received" (inside E1)
E8. endEvent "Application issued" (inside E1)
E9. callActivity "Manual Check" (inside E1)
E10. exclusiveGateway "Decision?" (inside E1)
E11. subProcess (no label) (inside E1)
E12. userTask "Handle Timeout" (inside E11)
E13. boundaryEvent with errorEventDefinition "Fraud detected" (inside E9)
E14. startEvent with errorEventDefinition "Timeout" (inside E11)
E15. endEvent with messageEventDefinition "Timeout handled" (inside E11)
E16. sendTask "Report fraud" (inside E1)
E17. endEvent with terminateEventDefinition "Application canceled due to fraud" (inside E1)
E18. subProcess (no label) (inside E1)
E19. serviceTask "Cancel application" (inside E18)
E20. parallelGateway (no label) (inside E18)
E21. startEvent with messageEventDefinition "Cancelation requested" (inside E18)
E22. endEvent with messageEventDefinition "Customer notified about successful cancelation" (inside E18)
E23. serviceTask "Reject application" (inside E1)
E24. serviceTask "Send rejection" (inside E1)
E25. endEvent "Application rejected" (inside E1)
E26. endEvent with messageEventDefinition "Operations Team notified about successful cancelation" (inside E18)

Relationships:
R1. sequenceFlow from E2 to E3
R2. sequenceFlow from E23 to E24
R3. sequenceFlow from E24 to E25
R4. sequenceFlow from E6 to E23 "Red (severe risk)"
R5. sequenceFlow from E3 to E6
R6. sequenceFlow from E6 to E4 "Green (no risk)"
R7. sequenceFlow from E4 to E5
R8. sequenceFlow from E5 to E8
R9. sequenceFlow from E10 to E4 "Application accepted"
R10. sequenceFlow from E10 to E23 "Application declined"
R11. sequenceFlow from E7 to E2
R12. sequenceFlow from E6 to E9 "Yellow (moderate risk)"
R13. sequenceFlow from E9 to E10
R14. sequenceFlow from E13 to E16
R15. sequenceFlow from E16 to E17
R16. sequenceFlow from E14 to E12
R17. sequenceFlow from E12 to E15
R18. sequenceFlow from E21 to E19
R19. sequenceFlow from E19 to E20
R20. sequenceFlow from E20 to E22
R21. sequenceFlow from E20 to E26
