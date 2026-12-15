Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 24 elemen dan 27 hubungan.
Judul: E_j01

Elemen:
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
E12. parallelGateway (tanpa label)
E13. exclusiveGateway "Job interview successful?"
E14. parallelGateway (tanpa label)
E15. exclusiveGateway (tanpa label)
E16. exclusiveGateway "Job application successful?"
E17. exclusiveGateway "Job permanent?"
E18. exclusiveGateway "Company rating above C?"
E19. exclusiveGateway (tanpa label)
E20. startEvent "Unemployed"
E21. intermediateThrowEvent "Feedback on application received"
E22. intermediateCatchEvent dengan timerEventDefinition "Probation phase finished"
E23. endEvent "Application process finished"
E24. serviceTask "Receive potential job offers"

Hubungan:
R1. sequenceFlow dari E3 ke E4
R2. sequenceFlow dari E16 ke E7 "yes"
R3. sequenceFlow dari E7 ke E13
R4. sequenceFlow dari E8 ke E22
R5. sequenceFlow dari E13 ke E8 "yes"
R6. sequenceFlow dari E22 ke E9
R7. sequenceFlow dari E9 ke E10
R8. sequenceFlow dari E10 ke E11
R9. sequenceFlow dari E11 ke E14
R10. sequenceFlow dari E17 ke E18 "yes"
R11. sequenceFlow dari E20 ke E15
R12. sequenceFlow dari E4 ke E5
R13. sequenceFlow dari E5 ke E12
R14. sequenceFlow dari E12 ke E1
R15. sequenceFlow dari E14 ke E17
R16. sequenceFlow dari E1 ke E14
R17. sequenceFlow dari E18 ke E19 "yes"
R18. sequenceFlow dari E18 ke E24 "no"
R19. sequenceFlow dari E6 ke E21
R20. sequenceFlow dari E21 ke E16
R21. sequenceFlow dari E12 ke E6
R22. sequenceFlow dari E15 ke E3
R23. sequenceFlow dari E16 ke E15 "no"
R24. sequenceFlow dari E13 ke E15 "no"
R25. sequenceFlow dari E19 ke E23
R26. sequenceFlow dari E24 ke E19
R27. sequenceFlow dari E17 ke E2 "no"
