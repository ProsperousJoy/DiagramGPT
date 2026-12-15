Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 8 elemen dan 9 hubungan.
Judul: A.2.0

Elemen:
E1. task "Task 2"
E2. endEvent "End Event"
E3. task "Task 1"
E4. task "Task 3"
E5. exclusiveGateway "Gateway (Split Flow)"
E6. startEvent "Start Event"
E7. exclusiveGateway "Gateway (Merge Flows)"
E8. task "Task 4"

Hubungan:
R1. sequenceFlow dari E6 ke E3
R2. sequenceFlow dari E3 ke E5
R3. sequenceFlow dari E5 ke E1
R4. sequenceFlow dari E1 ke E2
R5. sequenceFlow dari E4 ke E7
R6. sequenceFlow dari E8 ke E7
R7. sequenceFlow dari E7 ke E2
R8. sequenceFlow dari E5 ke E4
R9. sequenceFlow dari E5 ke E8
