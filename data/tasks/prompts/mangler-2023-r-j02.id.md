Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 20 elemen dan 23 hubungan.
Judul: R_j02

Elemen:
E1. serviceTask "Print error codes"
E2. serviceTask "Clear error codes"
E3. userTask "Shut down machine"
E4. endEvent "Inspection completed"
E5. parallelGateway (tanpa label)
E6. manualTask "Visual inspection"
E7. parallelGateway (tanpa label)
E8. exclusiveGateway "Machine faulty?"
E9. exclusiveGateway "Repair profitable?"
E10. userTask "Turn off testing device"
E11. userTask "Choose configuration"
E12. userTask "Repair machine"
E13. exclusiveGateway (tanpa label)
E14. exclusiveGateway "Error exists?"
E15. exclusiveGateway (tanpa label)
E16. startEvent "Testing device connected"
E17. userTask "Perform test run"
E18. serviceTask "Read error codes"
E19. userTask "Write final report"
E20. exclusiveGateway (tanpa label)

Hubungan:
R1. sequenceFlow dari E16 ke E11
R2. sequenceFlow dari E1 ke E5
R3. sequenceFlow dari E5 ke E6
R4. sequenceFlow dari E5 ke E2
R5. sequenceFlow dari E6 ke E7
R6. sequenceFlow dari E2 ke E7
R7. sequenceFlow dari E17 ke E18
R8. sequenceFlow dari E18 ke E14
R9. sequenceFlow dari E7 ke E8
R10. sequenceFlow dari E10 ke E4
R11. sequenceFlow dari E13 ke E17
R12. sequenceFlow dari E19 ke E10
R13. sequenceFlow dari E12 ke E15
R14. sequenceFlow dari E3 ke E15
R15. sequenceFlow dari E15 ke E20
R16. sequenceFlow dari E20 ke E19
R17. sequenceFlow dari E11 ke E13
R18. sequenceFlow dari E14 ke E1 "Yes"
R19. sequenceFlow dari E8 ke E13 "No"
R20. sequenceFlow dari E8 ke E9 "Yes"
R21. sequenceFlow dari E9 ke E12 "Yes"
R22. sequenceFlow dari E9 ke E3 "No"
R23. sequenceFlow dari E14 ke E20 "No"
