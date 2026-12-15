Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 6 elemen dan 4 hubungan.
Judul: Examples - DI -Collapsed Sub-Process

Elemen:
E1. subProcess "SubProcess"
E2. endEvent "EndEvent"
E3. startEvent "StartEvent"
E4. task "Activity" (di dalam E1)
E5. endEvent "SubProcessEnd" (di dalam E1)
E6. startEvent "SubProcessStart" (di dalam E1)

Hubungan:
R1. sequenceFlow dari E6 ke E4 "b"
R2. sequenceFlow dari E4 ke E5 "c"
R3. sequenceFlow dari E1 ke E2 "d"
R4. sequenceFlow dari E3 ke E1 "a"
