Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 20 elemen dan 23 hubungan.
Judul: M_j02

Elemen:
E1. manualTask "Fix problems"
E2. userTask "Design individual parts"
E3. manualTask "Renegotiate contract"
E4. userTask "Make test flight"
E5. userTask "Define requirements"
E6. serviceTask "Order parts"
E7. userTask "Assemble plane"
E8. serviceTask "Notify customer"
E9. userTask "Deliver plane"
E10. exclusiveGateway "base model?"
E11. exclusiveGateway (tanpa label)
E12. exclusiveGateway (tanpa label)
E13. parallelGateway (tanpa label)
E14. parallelGateway (tanpa label)
E15. exclusiveGateway "Test successful?"
E16. exclusiveGateway "Customer satisfied?"
E17. exclusiveGateway (tanpa label)
E18. startEvent "Order received"
E19. endEvent "order completed"
E20. serviceTask "Create test protocol"

Hubungan:
R1. sequenceFlow dari E18 ke E5
R2. sequenceFlow dari E5 ke E10
R3. sequenceFlow dari E13 ke E20
R4. sequenceFlow dari E7 ke E12
R5. sequenceFlow dari E13 ke E4
R6. sequenceFlow dari E20 ke E14
R7. sequenceFlow dari E4 ke E14
R8. sequenceFlow dari E14 ke E15
R9. sequenceFlow dari E15 ke E1 "No"
R10. sequenceFlow dari E1 ke E12
R11. sequenceFlow dari E12 ke E13
R12. sequenceFlow dari E15 ke E8 "Yes"
R13. sequenceFlow dari E9 ke E19
R14. sequenceFlow dari E10 ke E11 "Yes"
R15. sequenceFlow dari E10 ke E2 "No"
R16. sequenceFlow dari E2 ke E11
R17. sequenceFlow dari E6 ke E7
R18. sequenceFlow dari E11 ke E6
R19. sequenceFlow dari E8 ke E16
R20. sequenceFlow dari E16 ke E17 "Yes"
R21. sequenceFlow dari E16 ke E3 "No"
R22. sequenceFlow dari E3 ke E17
R23. sequenceFlow dari E17 ke E9
