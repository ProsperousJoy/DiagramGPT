Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 31 elemen dan 32 hubungan.
Judul: R_j03

Elemen:
E1. serviceTask "Service orders additional parts"
E2. dataObjectReference "Symptoms"
E3. intermediateCatchEvent dengan conditionalEventDefinition "Additional parts arrive"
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
E18. parallelGateway (tanpa label)
E19. exclusiveGateway (tanpa label)
E20. exclusiveGateway "Additional parts needed?"
E21. exclusiveGateway "Submit a rating?"
E22. parallelGateway (tanpa label)
E23. intermediateCatchEvent dengan timerEventDefinition "Wait until service facility arrives"
E24. startEvent "Fridge makes strange noises"
E25. endEvent "Rapair is process over"
E26. manualTask "Collect fridge type data"
E27. dataObjectReference "Symptoms"
E28. dataObjectReference "Type of fridge"
E29. textAnnotation "A system provides the user with several free dates automatically from which he can choose"
E30. textAnnotation "Additional Notes: The process is described as a repair process for the fridge and not as an individual process for the user"
E31. dataObjectReference "Type of fridge"

Hubungan:
R1. dataInputAssociation dari E27 ke E13
R2. dataInputAssociation dari E28 ke E13
R3. dataOutputAssociation dari E9 ke E2
R4. dataOutputAssociation dari E26 ke E31
R5. sequenceFlow dari E10 ke E11
R6. sequenceFlow dari E17 ke E21
R7. sequenceFlow dari E13 ke E14
R8. sequenceFlow dari E15 ke E23
R9. sequenceFlow dari E23 ke E16
R10. sequenceFlow dari E16 ke E20
R11. sequenceFlow dari E14 ke E19
R12. sequenceFlow dari E19 ke E15
R13. sequenceFlow dari E18 ke E9
R14. sequenceFlow dari E18 ke E26
R15. sequenceFlow dari E20 ke E17 "No. Fridge is repaired"
R16. sequenceFlow dari E11 ke E12
R17. sequenceFlow dari E20 ke E5 "Yes. Fridge is not repaired"
R18. sequenceFlow dari E5 ke E6 "Yes"
R19. sequenceFlow dari E5 ke E1 "No"
R20. sequenceFlow dari E21 ke E25 "Do not submit a rating"
R21. sequenceFlow dari E21 ke E10 "Submit a rating"
R22. sequenceFlow dari E26 ke E22
R23. sequenceFlow dari E22 ke E13
R24. sequenceFlow dari E9 ke E22
R25. sequenceFlow dari E24 ke E18
R26. sequenceFlow dari E3 ke E19
R27. sequenceFlow dari E1 ke E3
R28. sequenceFlow dari E6 ke E19
R29. association dari E14 ke E7
R30. association dari E15 ke E29
R31. association dari E6 ke E4
R32. association dari E11 ke E8
