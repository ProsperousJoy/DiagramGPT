Draw the following BPMN diagram in BPMN 2.0 XML. It has 8 elements and 9 relationships.
Title: A.2.0

Elements:
E1. task "Task 2"
E2. endEvent "End Event"
E3. task "Task 1"
E4. task "Task 3"
E5. exclusiveGateway "Gateway (Split Flow)"
E6. startEvent "Start Event"
E7. exclusiveGateway "Gateway (Merge Flows)"
E8. task "Task 4"

Relationships:
R1. sequenceFlow from E6 to E3
R2. sequenceFlow from E3 to E5
R3. sequenceFlow from E5 to E1
R4. sequenceFlow from E1 to E2
R5. sequenceFlow from E4 to E7
R6. sequenceFlow from E8 to E7
R7. sequenceFlow from E7 to E2
R8. sequenceFlow from E5 to E4
R9. sequenceFlow from E5 to E8
