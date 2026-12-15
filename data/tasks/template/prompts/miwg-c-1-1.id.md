Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 13 elemen dan 13 hubungan.
Judul: C.1.1

Elemen:
E1. userTask "Assign Approver"
E2. userTask "Rechnung klären"
E3. exclusiveGateway "Review successful?"
E4. startEvent "Invoice received"
E5. endEvent "Invoice not processed"
E6. dataObjectReference "approver"
E7. dataObjectReference "clarified"
E8. userTask "Approve Invoice"
E9. exclusiveGateway "Invoice approved?"
E10. dataObjectReference "approved"
E11. userTask "Prepare Bank Transfer"
E12. serviceTask "Archive Invoice"
E13. endEvent "Invoice processed"

Hubungan:
R1. dataOutputAssociation dari E8 ke E10
R2. dataOutputAssociation dari E1 ke E6
R3. dataOutputAssociation dari E2 ke E7
R4. sequenceFlow dari E9 ke E11 "yes"
R5. sequenceFlow dari E9 ke E2 "no"
R6. sequenceFlow dari E3 ke E8 "yes"
R7. sequenceFlow dari E3 ke E5 "no"
R8. sequenceFlow dari E8 ke E9
R9. sequenceFlow dari E2 ke E3
R10. sequenceFlow dari E1 ke E8
R11. sequenceFlow dari E11 ke E12
R12. sequenceFlow dari E12 ke E13
R13. sequenceFlow dari E4 ke E1
