Draw the following BPMN diagram in BPMN 2.0 XML. It has 6 elements and 2 relationships.
Title: Examples - DI - Vertical Collaboration

Elements:
E1. participant "Pool A"
E2. participant "Pool B"
E3. lane "Lane 1" (inside E1)
E4. lane "Lane 2" (inside E1)
E5. sendTask "Sending" (inside E4)
E6. receiveTask "Receiving" (inside E3)

Relationships:
R1. messageFlow from E2 to E6 "b"
R2. messageFlow from E5 to E2 "a"
