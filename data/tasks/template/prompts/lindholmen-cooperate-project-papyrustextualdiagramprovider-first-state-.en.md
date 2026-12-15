Draw the following UML diagram in UML XMI. It has 9 elements and 7 relationships.
Title: First State Diagram

Elements:
E1. StateMachine "StateMachine1"
E2. Region "Region1" (inside E1)
E3. State "Navi On" (inside E2)
E4. Region "Region1" (inside E3)
E5. Pseudostate with kind=initial "Navi On Start" (inside E4)
E6. State "No GPS Signal" (inside E4)
E7. State "GPS Signal" (inside E4)
E8. Pseudostate with kind=initial "Start" (inside E2)
E9. State "Navi Off" (inside E2)

Relationships:
R1. Transition from E8 to E9
R2. Transition from E9 to E3
R3. Transition from E3 to E9
R4. Transition from E5 to E6
R5. Transition from E6 to E7
R6. Transition from E7 to E6
R7. Transition from E3 to E9
