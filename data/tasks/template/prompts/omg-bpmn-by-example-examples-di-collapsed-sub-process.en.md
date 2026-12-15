Draw the following BPMN diagram in BPMN 2.0 XML. It has 6 elements and 4 relationships.
Title: Examples - DI -Collapsed Sub-Process

Elements:
E1. subProcess "SubProcess"
E2. endEvent "EndEvent"
E3. startEvent "StartEvent"
E4. task "Activity" (inside E1)
E5. endEvent "SubProcessEnd" (inside E1)
E6. startEvent "SubProcessStart" (inside E1)

Relationships:
R1. sequenceFlow from E6 to E4 "b"
R2. sequenceFlow from E4 to E5 "c"
R3. sequenceFlow from E1 to E2 "d"
R4. sequenceFlow from E3 to E1 "a"
