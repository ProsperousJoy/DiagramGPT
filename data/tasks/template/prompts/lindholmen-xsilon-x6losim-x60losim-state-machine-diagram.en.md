Draw the following UML diagram in UML XMI. It has 7 elements and 6 relationships.
Title: x60losim State Machine Diagram

Elements:
E1. StateMachine "NetSim PhysicalMedium State Machine"
E2. Region (no label) (inside E1)
E3. Pseudostate with kind=initial "start" (inside E2)
E4. State "Idle" (inside E2)
E5. State "TX_802514_FRAME" (inside E2)
E6. State "Stopping" (inside E2)
E7. State "Stopped" (inside E2)

Relationships:
R1. Transition from E3 to E4
R2. Transition from E4 to E5
R3. Transition from E5 to E4
R4. Transition from E4 to E6
R5. Transition from E5 to E6
R6. Transition from E6 to E7
