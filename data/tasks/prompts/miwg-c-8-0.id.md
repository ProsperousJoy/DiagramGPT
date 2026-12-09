Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 24 elemen dan 22 hubungan.
Judul: C.8.0

Elemen:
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
E14. exclusiveGateway (tanpa label)
E15. exclusiveGateway (tanpa label)
E16. endEvent "Vacation Approved by Manager"
E17. boundaryEvent dengan errorEventDefinition (tanpa label) (di dalam E8)
E18. dataOutput "Vacation Approval"
E19. sendTask "Notify Employee of Refusal"
E20. endEvent "Vacation Refused by Manager"
E21. dataOutput "Reason"
E22. sendTask "Notify Employee of Refusal"
E23. endEvent "Vacation Refused Automatically"
E24. endEvent "Employee not found"

Hubungan:
R1. dataInputAssociation dari E1 ke E9
R2. dataInputAssociation dari E5 ke E9
R3. dataOutputAssociation dari E9 ke E18
R4. dataOutputAssociation dari E9 ke E21
R5. dataInputAssociation dari E6 ke E8
R6. dataOutputAssociation dari E8 ke E7
R7. sequenceFlow dari E13 ke E8
R8. sequenceFlow dari E12 ke E16
R9. sequenceFlow dari E14 ke E22 "Refused"
R10. sequenceFlow dari E8 ke E9
R11. sequenceFlow dari E19 ke E20
R12. sequenceFlow dari E22 ke E23
R13. sequenceFlow dari E15 ke E19 "Refused"
R14. sequenceFlow dari E15 ke E11 "Approved"
R15. sequenceFlow dari E11 ke E12
R16. sequenceFlow dari E2 ke E3
R17. sequenceFlow dari E14 ke E2 "Approved"
R18. sequenceFlow dari E10 ke E15
R19. sequenceFlow dari E17 ke E24
R20. sequenceFlow dari E3 ke E4
R21. sequenceFlow dari E14 ke E10 "Manual Validation Required"
R22. sequenceFlow dari E9 ke E14
