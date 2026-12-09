Draw the following BPMN diagram in BPMN 2.0 XML. It has 10 elements and 8 relationships.
Title: A.3.0

Elements:
E1. task "Task 3"
E2. boundaryEvent with messageEventDefinition, cancelActivity=false "Boundary Intermediate Event Non-Interrupting Message" (inside E3)
E3. subProcess "Collapsed Sub-Process"
E4. task "Task 1"
E5. task "Task 2"
E6. endEvent "End Event 1"
E7. startEvent "Start Event"
E8. boundaryEvent with escalationEventDefinition "Boundary Intermediate Event Interrupting Escalation" (inside E3)
E9. task "Task 4"
E10. endEvent "End Event 2"

Relationships:
R1. sequenceFlow from E7 to E4
R2. sequenceFlow from E4 to E3
R3. sequenceFlow from E8 to E9
R4. sequenceFlow from E2 to E1
R5. sequenceFlow from E3 to E5
R6. sequenceFlow from E5 to E6
R7. sequenceFlow from E1 to E6
R8. sequenceFlow from E9 to E10
