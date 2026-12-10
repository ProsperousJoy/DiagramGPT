Draw the following BPMN diagram in BPMN 2.0 XML. It has 24 elements and 22 relationships.
Title: C.8.0

Elements:
E1. dataInput "From"
E2. sendTask "Notify Employee of Approval"
E3. serviceTask "Update Remaining Vacation"
E4. endEvent "Vacation Approved Automatically"
E5. dataInput "To"
E6. dataInput "Employee Badge Number"
E7. dataObjectReference "Current Vacation Status"
E8. serviceTask "Fetch Vacation Information"
E9. businessRuleTask "Vacation Approval"
E10. userTask "Manually Approve Vacation"
E11. sendTask "Notify Employee of Approval"
E12. serviceTask "Update Remaining Vacation"
E13. startEvent "Vacation Request Received"
E14. exclusiveGateway (no label)
E15. exclusiveGateway (no label)
E16. endEvent "Vacation Approved by Manager"
E17. boundaryEvent with errorEventDefinition (no label) (inside E8)
E18. dataOutput "Vacation Approval"
E19. sendTask "Notify Employee of Refusal"
E20. endEvent "Vacation Refused by Manager"
E21. dataOutput "Reason"
E22. sendTask "Notify Employee of Refusal"
E23. endEvent "Vacation Refused Automatically"
E24. endEvent "Employee not found"

Relationships:
R1. dataInputAssociation from E1 to E9
R2. dataInputAssociation from E5 to E9
R3. dataOutputAssociation from E9 to E18
R4. dataOutputAssociation from E9 to E21
R5. dataInputAssociation from E6 to E8
R6. dataOutputAssociation from E8 to E7
R7. sequenceFlow from E13 to E8
R8. sequenceFlow from E12 to E16
R9. sequenceFlow from E14 to E22 "Refused"
R10. sequenceFlow from E8 to E9
R11. sequenceFlow from E19 to E20
R12. sequenceFlow from E22 to E23
R13. sequenceFlow from E15 to E19 "Refused"
R14. sequenceFlow from E15 to E11 "Approved"
R15. sequenceFlow from E11 to E12
R16. sequenceFlow from E2 to E3
R17. sequenceFlow from E14 to E2 "Approved"
R18. sequenceFlow from E10 to E15
R19. sequenceFlow from E17 to E24
R20. sequenceFlow from E3 to E4
R21. sequenceFlow from E14 to E10 "Manual Validation Required"
R22. sequenceFlow from E9 to E14
