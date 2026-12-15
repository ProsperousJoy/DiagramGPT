Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 8 elemen dan 4 hubungan.
Judul: Examples - DI - Choreography

Elemen:
E1. subChoreography "SC"
E2. participant "Participant 1"
E3. choreographyTask "CT 1"
E4. choreographyTask "CT 2"
E5. endEvent "EndEvent"
E6. startEvent "StartEvent"
E7. participant "Participant 2"
E8. participant "Participant 3"

Hubungan:
R1. sequenceFlow dari E6 ke E3 "a"
R2. sequenceFlow dari E3 ke E4 "b"
R3. sequenceFlow dari E4 ke E1 "c"
R4. sequenceFlow dari E1 ke E5 "d"
