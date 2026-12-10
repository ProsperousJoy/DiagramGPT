Draw the following BPMN diagram in BPMN 2.0 XML. It has 8 elements and 11 relationships.
Title: A.2.1

Elements:
E1. task "Task 2"
E2. task "Task 1"
E3. task "Task 3"
E4. endEvent "End Event"
E5. exclusiveGateway "Gateway (Split Flow)"
E6. startEvent "Start Event"
E7. exclusiveGateway "Gateway (Merge Flows)"
E8. task "Task 4"

Relationships:
R1. sequenceFlow from E6 to E2
R2. sequenceFlow from E2 to E5
R3. sequenceFlow from E5 to E1 "Default"
R4. sequenceFlow from E1 to E4 "Condition"
R5. sequenceFlow from E3 to E7
R6. sequenceFlow from E8 to E7 "condition"
R7. sequenceFlow from E7 to E4
R8. sequenceFlow from E5 to E3
R9. sequenceFlow from E5 to E8
R10. sequenceFlow from E1 to E3
R11. sequenceFlow from E8 to E3
