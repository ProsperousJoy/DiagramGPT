Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 19 elemen dan 17 hubungan.
Judul: C.7.0

Elemen:
E1. participant "EU Bank"
E2. lane "Hiring manager" (di dalam E1)
E3. dataInput "Role required" (di dalam E1)
E4. dataOutput "Advertisement" (di dalam E1)
E5. dataObjectReference "Description" (di dalam E1)
E6. userTask "Write description" (di dalam E2)
E7. userTask "Approve advertisement" (di dalam E2)
E8. exclusiveGateway "Advertisement approved?" (di dalam E2)
E9. startEvent "Job vacancy" (di dalam E2)
E10. lane "Recruitment" (di dalam E1)
E11. serviceTask "Publish on homepage" (di dalam E10)
E12. userTask "Complete advertisement" (di dalam E10)
E13. parallelGateway (tanpa label) (di dalam E10)
E14. parallelGateway (tanpa label) (di dalam E10)
E15. endEvent "Vacancy advertised" (di dalam E10)
E16. businessRuleTask "Select other platforms" (di dalam E10)
E17. serviceTask "Publish on other platforms" (di dalam E10)
E18. dataObjectReference "Advertisement" (di dalam E1)
E19. dataObjectReference "Selected platforms" (di dalam E1)

Hubungan:
R1. dataOutputAssociation dari E6 ke E5
R2. dataInputAssociation dari E18 ke E7
R3. dataOutputAssociation dari E7 ke E4
R4. dataInputAssociation dari E5 ke E12
R5. dataOutputAssociation dari E12 ke E18
R6. sequenceFlow dari E9 ke E6
R7. sequenceFlow dari E6 ke E12
R8. sequenceFlow dari E12 ke E7
R9. sequenceFlow dari E7 ke E8
R10. sequenceFlow dari E8 ke E12 "No"
R11. sequenceFlow dari E8 ke E13 "Yes"
R12. sequenceFlow dari E13 ke E11
R13. sequenceFlow dari E13 ke E16
R14. sequenceFlow dari E11 ke E14
R15. sequenceFlow dari E16 ke E17
R16. sequenceFlow dari E14 ke E15
R17. sequenceFlow dari E17 ke E14
