Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 28 elemen dan 31 hubungan.
Judul: G_g01

Elemen:
E1. dataObjectReference "List of Games"
E2. userTask "Select Games"
E3. serviceTask "Download is started automatically"
E4. userTask "Prepare Games"
E5. manualTask "Start party"
E6. endEvent (tanpa label)
E7. exclusiveGateway "All games available?"
E8. exclusiveGateway (tanpa label)
E9. intermediateCatchEvent dengan messageEventDefinition "Receive list of games"
E10. userTask "Prepare Games"
E11. manualTask "Choose amount"
E12. parallelGateway (tanpa label)
E13. parallelGateway (tanpa label)
E14. exclusiveGateway "enough beer?"
E15. intermediateThrowEvent dengan messageEventDefinition "Request beer supply"
E16. intermediateCatchEvent dengan messageEventDefinition "Receive Answer"
E17. startEvent dengan messageEventDefinition "Send invitation"
E18. manualTask "Select beer"
E19. serviceTask "Price is calculated"
E20. manualTask "Start party"
E21. exclusiveGateway (tanpa label)
E22. exclusiveGateway (tanpa label)
E23. endEvent (tanpa label)
E24. serviceTask "Appointment is set automatically"
E25. exclusiveGateway ">= 8 Friends available?"
E26. intermediateThrowEvent dengan messageEventDefinition "Suggest appointment"
E27. intermediateCatchEvent dengan messageEventDefinition "receive answer"
E28. manualTask "Choose amount"

Hubungan:
R1. sequenceFlow dari E12 ke E26
R2. sequenceFlow dari E3 ke E4
R3. sequenceFlow dari E4 ke E8
R4. sequenceFlow dari E25 ke E26 "no"
R5. sequenceFlow dari E25 ke E24 "yes"
R6. sequenceFlow dari E24 ke E13
R7. sequenceFlow dari E8 ke E13
R8. sequenceFlow dari E7 ke E10 "yes"
R9. sequenceFlow dari E14 ke E5 "yes"
R10. sequenceFlow dari E14 ke E18 "no"
R11. sequenceFlow dari E5 ke E6
R12. sequenceFlow dari E20 ke E23
R13. sequenceFlow dari E18 ke E21
R14. sequenceFlow dari E28 ke E22
R15. sequenceFlow dari E11 ke E22
R16. sequenceFlow dari E22 ke E19
R17. sequenceFlow dari E26 ke E27
R18. sequenceFlow dari E27 ke E25
R19. sequenceFlow dari E16 ke E14
R20. sequenceFlow dari E13 ke E15
R21. sequenceFlow dari E15 ke E16
R22. sequenceFlow dari E10 ke E8
R23. sequenceFlow dari E7 ke E2 "no"
R24. sequenceFlow dari E2 ke E3
R25. sequenceFlow dari E21 ke E28 "Ottakringer"
R26. sequenceFlow dari E21 ke E11 "Gösser"
R27. sequenceFlow dari E17 ke E12
R28. sequenceFlow dari E12 ke E9
R29. sequenceFlow dari E9 ke E7
R30. sequenceFlow dari E19 ke E20
R31. association dari E1 ke E9
