Draw the following BPMN diagram in BPMN 2.0 XML. It has 31 elements and 32 relationships.
Title: R_j03

Elements:
E1. serviceTask "Service orders additional parts"
E2. dataObjectReference "Symptoms"
E3. intermediateCatchEvent with conditionalEventDefinition "Additional parts arrive"
E4. textAnnotation "Assumption: Parts might be in a warehouse"
E5. exclusiveGateway "Parts in stock?"
E6. manualTask "Collect additional parts in warehouse"
E7. textAnnotation "Assumption: Gets automatically selected"
E8. textAnnotation "Assumption: Rating is automatically evaluated by a system"
E9. userTask "Describe the symptoms"
E10. userTask "Rate Service Facility"
E11. serviceTask "Evaluate Rating"
E12. endEvent "Rapair process over"
E13. userTask "Send a report to the fridge service center"
E14. serviceTask "Select local service facility"
E15. serviceTask "Schedule an appointment for fridge repair"
E16. manualTask "Repair the fridge"
E17. manualTask "Confirm that fridge is okay"
E18. parallelGateway (no label)
E19. exclusiveGateway (no label)
E20. exclusiveGateway "Additional parts needed?"
E21. exclusiveGateway "Submit a rating?"
E22. parallelGateway (no label)
E23. intermediateCatchEvent with timerEventDefinition "Wait until service facility arrives"
E24. startEvent "Fridge makes strange noises"
E25. endEvent "Rapair is process over"
E26. manualTask "Collect fridge type data"
E27. dataObjectReference "Symptoms"
E28. dataObjectReference "Type of fridge"
E29. textAnnotation "A system provides the user with several free dates automatically from which he can choose"
E30. textAnnotation "Additional Notes: The process is described as a repair process for the fridge and not as an individual process for the user"
E31. dataObjectReference "Type of fridge"

Relationships:
R1. dataInputAssociation from E27 to E13
R2. dataInputAssociation from E28 to E13
R3. dataOutputAssociation from E9 to E2
R4. dataOutputAssociation from E26 to E31
R5. sequenceFlow from E10 to E11
R6. sequenceFlow from E17 to E21
R7. sequenceFlow from E13 to E14
R8. sequenceFlow from E15 to E23
R9. sequenceFlow from E23 to E16
R10. sequenceFlow from E16 to E20
R11. sequenceFlow from E14 to E19
R12. sequenceFlow from E19 to E15
R13. sequenceFlow from E18 to E9
R14. sequenceFlow from E18 to E26
R15. sequenceFlow from E20 to E17 "No. Fridge is repaired"
R16. sequenceFlow from E11 to E12
R17. sequenceFlow from E20 to E5 "Yes. Fridge is not repaired"
R18. sequenceFlow from E5 to E6 "Yes"
R19. sequenceFlow from E5 to E1 "No"
R20. sequenceFlow from E21 to E25 "Do not submit a rating"
R21. sequenceFlow from E21 to E10 "Submit a rating"
R22. sequenceFlow from E26 to E22
R23. sequenceFlow from E22 to E13
R24. sequenceFlow from E9 to E22
R25. sequenceFlow from E24 to E18
R26. sequenceFlow from E3 to E19
R27. sequenceFlow from E1 to E3
R28. sequenceFlow from E6 to E19
R29. association from E14 to E7
R30. association from E15 to E29
R31. association from E6 to E4
R32. association from E11 to E8
