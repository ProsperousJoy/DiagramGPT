Draw the following BPMN diagram in BPMN 2.0 XML. It has 25 elements and 22 relationships.
Title: C.8.1

Elements:
E1. participant "Vacation Request"
E2. dataInput "From" (inside E1)
E3. sendTask "Notify Employee of Approval" (inside E1)
E4. serviceTask "Update Remaining Vacation" (inside E1)
E5. endEvent "Vacation Approved Automatically" (inside E1)
E6. dataInput "To" (inside E1)
E7. dataInput "Employee Badge Number" (inside E1)
E8. dataObjectReference "Current Vacation Status" (inside E1)
E9. serviceTask "Fetch Vacation Information" (inside E1)
E10. businessRuleTask "Vacation Approval" (inside E1)
E11. userTask "Manually Approve Vacation" (inside E1)
E12. sendTask "Notify Employee of Approval" (inside E1)
E13. serviceTask "Update Remaining Vacation" (inside E1)
E14. exclusiveGateway (no label) (inside E1)
E15. exclusiveGateway (no label) (inside E1)
E16. endEvent "Vacation Approved by Manager" (inside E1)
E17. startEvent "Vacation Request Received" (inside E1)
E18. boundaryEvent with errorEventDefinition (no label) (inside E9)
E19. dataOutput "Vacation Approval" (inside E1)
E20. sendTask "Notify Employee of Refusal" (inside E1)
E21. endEvent "Vacation Refused by Manager" (inside E1)
E22. dataOutput "Reason" (inside E1)
E23. sendTask "Notify Employee of Refusal" (inside E1)
E24. endEvent "Vacation Refused Automatically" (inside E1)
E25. endEvent "Employee not found" (inside E1)

Relationships:
R1. dataInputAssociation from E7 to E9
R2. dataOutputAssociation from E9 to E8
R3. dataInputAssociation from E2 to E10
R4. dataInputAssociation from E6 to E10
R5. dataOutputAssociation from E10 to E19
R6. dataOutputAssociation from E10 to E22
R7. sequenceFlow from E17 to E9
R8. sequenceFlow from E10 to E14
R9. sequenceFlow from E14 to E23 "Refused"
R10. sequenceFlow from E23 to E24
R11. sequenceFlow from E14 to E11 "Manual Validation Required"
R12. sequenceFlow from E14 to E3 "Approved"
R13. sequenceFlow from E3 to E4
R14. sequenceFlow from E11 to E15
R15. sequenceFlow from E15 to E12 "Approved"
R16. sequenceFlow from E15 to E20 "Refused"
R17. sequenceFlow from E20 to E21
R18. sequenceFlow from E4 to E5
R19. sequenceFlow from E12 to E13
R20. sequenceFlow from E13 to E16
R21. sequenceFlow from E18 to E25
R22. sequenceFlow from E9 to E10
