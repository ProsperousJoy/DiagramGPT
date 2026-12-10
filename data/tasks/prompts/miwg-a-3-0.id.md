Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 10 elemen dan 8 hubungan.
Judul: A.3.0

Elemen:
E1. task "Task 3"
E2. boundaryEvent dengan messageEventDefinition, cancelActivity=false "Boundary Intermediate Event Non-Interrupting Message" (di dalam E3)
E3. subProcess "Collapsed Sub-Process"
E4. task "Task 1"
E5. task "Task 2"
E6. endEvent "End Event 1"
E7. startEvent "Start Event"
E8. boundaryEvent dengan escalationEventDefinition "Boundary Intermediate Event Interrupting Escalation" (di dalam E3)
E9. task "Task 4"
E10. endEvent "End Event 2"

Hubungan:
R1. sequenceFlow dari E7 ke E4
R2. sequenceFlow dari E4 ke E3
R3. sequenceFlow dari E8 ke E9
R4. sequenceFlow dari E2 ke E1
R5. sequenceFlow dari E3 ke E5
R6. sequenceFlow dari E5 ke E6
R7. sequenceFlow dari E1 ke E6
R8. sequenceFlow dari E9 ke E10
