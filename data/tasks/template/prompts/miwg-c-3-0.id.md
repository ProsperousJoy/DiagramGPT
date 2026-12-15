Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 14 elemen dan 15 hubungan.
Judul: C.3.0

Elemen:
E1. userTask "Replace fridge"
E2. endEvent "Fridge replaced"
E3. userTask "Analyse customer request"
E4. exclusiveGateway "Service type"
E5. startEvent dengan messageEventDefinition "Receive customer request"
E6. subProcess "Perform emergency repair"
E7. exclusiveGateway "Successful?"
E8. endEvent "Emergency repair completed"
E9. userTask "Perform repair (premium level)"
E10. exclusiveGateway "Service level"
E11. endEvent "Repair completed"
E12. boundaryEvent dengan timerEventDefinition "2 hours" (di dalam E9)
E13. userTask "Perform repair (standard level)"
E14. boundaryEvent dengan messageEventDefinition (tanpa label) (di dalam E13)

Hubungan:
R1. sequenceFlow dari E3 ke E4
R2. sequenceFlow dari E4 ke E1 "Warranty"
R3. sequenceFlow dari E4 ke E6 "Emergency service"
R4. sequenceFlow dari E4 ke E10 "Regular repair service"
R5. sequenceFlow dari E10 ke E13 "Standard"
R6. sequenceFlow dari E10 ke E9 "Premium"
R7. sequenceFlow dari E13 ke E11
R8. sequenceFlow dari E9 ke E11
R9. sequenceFlow dari E6 ke E7
R10. sequenceFlow dari E1 ke E2
R11. sequenceFlow dari E7 ke E8 "yes"
R12. sequenceFlow dari E7 ke E1 "no"
R13. sequenceFlow dari E5 ke E3
R14. sequenceFlow dari E12 ke E6
R15. sequenceFlow dari E14 ke E9
