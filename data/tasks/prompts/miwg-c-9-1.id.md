Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 11 elemen dan 7 hubungan.
Judul: C.9.1

Elemen:
E1. participant "Document Request"
E2. sendTask "Request document" (di dalam E1)
E3. receiveTask "Wait for answer" (di dalam E1)
E4. startEvent "Document requested" (di dalam E1)
E5. endEvent "Document received" (di dalam E1)
E6. boundaryEvent dengan timerEventDefinition, cancelActivity=false "daily" (di dalam E3)
E7. boundaryEvent dengan timerEventDefinition "1 week" (di dalam E3)
E8. userTask "Call customer" (di dalam E1)
E9. endEvent "Answer received" (di dalam E1)
E10. sendTask "Send reminder email" (di dalam E1)
E11. endEvent "Email sent" (di dalam E1)

Hubungan:
R1. sequenceFlow dari E3 ke E5
R2. sequenceFlow dari E7 ke E8
R3. sequenceFlow dari E6 ke E10
R4. sequenceFlow dari E10 ke E11
R5. sequenceFlow dari E8 ke E9
R6. sequenceFlow dari E2 ke E3
R7. sequenceFlow dari E4 ke E2
