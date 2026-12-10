Draw the following BPMN diagram in BPMN 2.0 XML. It has 19 elements and 17 relationships.
Title: C.7.0

Elements:
E1. participant "EU Bank"
E2. lane "Hiring manager" (inside E1)
E3. dataInput "Role required" (inside E1)
E4. dataOutput "Advertisement" (inside E1)
E5. dataObjectReference "Description" (inside E1)
E6. userTask "Write description" (inside E2)
E7. userTask "Approve advertisement" (inside E2)
E8. exclusiveGateway "Advertisement approved?" (inside E2)
E9. startEvent "Job vacancy" (inside E2)
E10. lane "Recruitment" (inside E1)
E11. serviceTask "Publish on homepage" (inside E10)
E12. userTask "Complete advertisement" (inside E10)
E13. parallelGateway (no label) (inside E10)
E14. parallelGateway (no label) (inside E10)
E15. endEvent "Vacancy advertised" (inside E10)
E16. businessRuleTask "Select other platforms" (inside E10)
E17. serviceTask "Publish on other platforms" (inside E10)
E18. dataObjectReference "Advertisement" (inside E1)
E19. dataObjectReference "Selected platforms" (inside E1)

Relationships:
R1. dataOutputAssociation from E6 to E5
R2. dataInputAssociation from E18 to E7
R3. dataOutputAssociation from E7 to E4
R4. dataInputAssociation from E5 to E12
R5. dataOutputAssociation from E12 to E18
R6. sequenceFlow from E9 to E6
R7. sequenceFlow from E6 to E12
R8. sequenceFlow from E12 to E7
R9. sequenceFlow from E7 to E8
R10. sequenceFlow from E8 to E12 "No"
R11. sequenceFlow from E8 to E13 "Yes"
R12. sequenceFlow from E13 to E11
R13. sequenceFlow from E13 to E16
R14. sequenceFlow from E11 to E14
R15. sequenceFlow from E16 to E17
R16. sequenceFlow from E14 to E15
R17. sequenceFlow from E17 to E14
