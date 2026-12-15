Draw the following UML diagram in UML XMI. It has 6 elements and 2 relationships.
Title: Behaviors_002_Test

Elements:
E1. StateMachine "Behavior002_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. Pseudostate with kind=initial "Initial1" (inside E2)
E4. State "S1" (inside E2)
E5. Activity "exit" (inside E4)
E6. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E3 to E4 "T1"
R2. Transition from E4 to E6 "T2"
