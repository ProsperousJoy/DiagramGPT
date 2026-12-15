Draw the following BPMN diagram in BPMN 2.0 XML. It has 6 elements and 4 relationships.
Title: Examples - DI - Expanded Sub-Process

Elements:
E1. subProcess "SubProcess"
E2. task "Activity" (inside E1)
E3. endEvent "SubProcessEnd" (inside E1)
E4. endEvent "EndEvent"
E5. startEvent "StartEvent"
E6. startEvent "SubProcessStart" (inside E1)

Relationships:
R1. sequenceFlow from E6 to E2 "b"
R2. sequenceFlow from E2 to E3 "c"
R3. sequenceFlow from E5 to E1 "a"
R4. sequenceFlow from E1 to E4 "d"
