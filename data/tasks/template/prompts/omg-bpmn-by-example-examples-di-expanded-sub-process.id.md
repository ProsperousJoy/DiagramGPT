Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 6 elemen dan 4 hubungan.
Judul: Examples - DI - Expanded Sub-Process

Elemen:
E1. subProcess "SubProcess"
E2. task "Activity" (di dalam E1)
E3. endEvent "SubProcessEnd" (di dalam E1)
E4. endEvent "EndEvent"
E5. startEvent "StartEvent"
E6. startEvent "SubProcessStart" (di dalam E1)

Hubungan:
R1. sequenceFlow dari E6 ke E2 "b"
R2. sequenceFlow dari E2 ke E3 "c"
R3. sequenceFlow dari E5 ke E1 "a"
R4. sequenceFlow dari E1 ke E4 "d"
