Draw the following BPMN diagram in BPMN 2.0 XML. It has 8 elements and 4 relationships.
Title: Examples - DI - Choreography

Elements:
E1. subChoreography "SC"
E2. participant "Participant 1"
E3. choreographyTask "CT 1"
E4. choreographyTask "CT 2"
E5. endEvent "EndEvent"
E6. startEvent "StartEvent"
E7. participant "Participant 2"
E8. participant "Participant 3"

Relationships:
R1. sequenceFlow from E6 to E3 "a"
R2. sequenceFlow from E3 to E4 "b"
R3. sequenceFlow from E4 to E1 "c"
R4. sequenceFlow from E1 to E5 "d"
