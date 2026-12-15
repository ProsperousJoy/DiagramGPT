Draw the following BPMN diagram in BPMN 2.0 XML. It has 11 elements and 7 relationships.
Title: C.9.1

Elements:
E1. participant "Document Request"
E2. sendTask "Request document" (inside E1)
E3. receiveTask "Wait for answer" (inside E1)
E4. startEvent "Document requested" (inside E1)
E5. endEvent "Document received" (inside E1)
E6. boundaryEvent with timerEventDefinition, cancelActivity=false "daily" (inside E3)
E7. boundaryEvent with timerEventDefinition "1 week" (inside E3)
E8. userTask "Call customer" (inside E1)
E9. endEvent "Answer received" (inside E1)
E10. sendTask "Send reminder email" (inside E1)
E11. endEvent "Email sent" (inside E1)

Relationships:
R1. sequenceFlow from E3 to E5
R2. sequenceFlow from E7 to E8
R3. sequenceFlow from E6 to E10
R4. sequenceFlow from E10 to E11
R5. sequenceFlow from E8 to E9
R6. sequenceFlow from E2 to E3
R7. sequenceFlow from E4 to E2
