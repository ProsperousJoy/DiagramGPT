Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 25 elemen dan 22 hubungan.
Judul: C.8.1

Elemen:
E1. participant "Vacation Request"
E2. dataInput "From" (di dalam E1)
E3. sendTask "Notify Employee of Approval" (di dalam E1)
E4. serviceTask "Update Remaining Vacation" (di dalam E1)
E5. endEvent "Vacation Approved Automatically" (di dalam E1)
E6. dataInput "To" (di dalam E1)
E7. dataInput "Employee Badge Number" (di dalam E1)
E8. dataObjectReference "Current Vacation Status" (di dalam E1)
E9. serviceTask "Fetch Vacation Information" (di dalam E1)
E10. businessRuleTask "Vacation Approval" (di dalam E1)
E11. userTask "Manually Approve Vacation" (di dalam E1)
E12. sendTask "Notify Employee of Approval" (di dalam E1)
E13. serviceTask "Update Remaining Vacation" (di dalam E1)
E14. exclusiveGateway (tanpa label) (di dalam E1)
E15. exclusiveGateway (tanpa label) (di dalam E1)
E16. endEvent "Vacation Approved by Manager" (di dalam E1)
E17. startEvent "Vacation Request Received" (di dalam E1)
E18. boundaryEvent dengan errorEventDefinition (tanpa label) (di dalam E9)
E19. dataOutput "Vacation Approval" (di dalam E1)
E20. sendTask "Notify Employee of Refusal" (di dalam E1)
E21. endEvent "Vacation Refused by Manager" (di dalam E1)
E22. dataOutput "Reason" (di dalam E1)
E23. sendTask "Notify Employee of Refusal" (di dalam E1)
E24. endEvent "Vacation Refused Automatically" (di dalam E1)
E25. endEvent "Employee not found" (di dalam E1)

Hubungan:
R1. dataInputAssociation dari E7 ke E9
R2. dataOutputAssociation dari E9 ke E8
R3. dataInputAssociation dari E2 ke E10
R4. dataInputAssociation dari E6 ke E10
R5. dataOutputAssociation dari E10 ke E19
R6. dataOutputAssociation dari E10 ke E22
R7. sequenceFlow dari E17 ke E9
R8. sequenceFlow dari E10 ke E14
R9. sequenceFlow dari E14 ke E23 "Refused"
R10. sequenceFlow dari E23 ke E24
R11. sequenceFlow dari E14 ke E11 "Manual Validation Required"
R12. sequenceFlow dari E14 ke E3 "Approved"
R13. sequenceFlow dari E3 ke E4
R14. sequenceFlow dari E11 ke E15
R15. sequenceFlow dari E15 ke E12 "Approved"
R16. sequenceFlow dari E15 ke E20 "Refused"
R17. sequenceFlow dari E20 ke E21
R18. sequenceFlow dari E4 ke E5
R19. sequenceFlow dari E12 ke E13
R20. sequenceFlow dari E13 ke E16
R21. sequenceFlow dari E18 ke E25
R22. sequenceFlow dari E9 ke E10
