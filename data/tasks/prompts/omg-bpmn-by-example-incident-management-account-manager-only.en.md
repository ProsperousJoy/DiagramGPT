Draw the following BPMN diagram in BPMN 2.0 XML. It has 10 elements and 13 relationships.
Title: Incident Management(Account Manager Only)

Elements:
E1. participant "VIP customer"
E2. participant "Key account manager"
E3. manualTask "Explain solution" (inside E2)
E4. endEvent (no label) (inside E2)
E5. manualTask "Get problem description" (inside E2)
E6. manualTask "Send mail to support system" (inside E2)
E7. exclusiveGateway "Can handle myself?" (inside E2)
E8. intermediateCatchEvent with messageEventDefinition "Answer received" (inside E2)
E9. startEvent with messageEventDefinition "Customer has a problem" (inside E2)
E10. participant "Trouble Ticket System"

Relationships:
R1. sequenceFlow from E9 to E5
R2. sequenceFlow from E5 to E7
R3. sequenceFlow from E7 to E6 "no"
R4. sequenceFlow from E7 to E3 "yes"
R5. sequenceFlow from E6 to E8
R6. sequenceFlow from E8 to E3
R7. sequenceFlow from E3 to E4
R8. messageFlow from E1 to E5
R9. messageFlow from E1 to E9
R10. messageFlow from E5 to E1
R11. messageFlow from E3 to E1
R12. messageFlow from E6 to E10
R13. messageFlow from E10 to E8
