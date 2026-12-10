Draw the following UML diagram in UML XMI. It has 6 elements and 2 relationships.
Title: entry_behavior_execution_SM

Elements:
E1. StateMachine "Behavior001_Test$behavior$1"
E2. Region "Region1" (inside E1)
E3. State "S1" (inside E2)
E4. Activity "entry" (inside E3)
E5. Pseudostate with kind=initial "Initial1" (inside E2)
E6. FinalState "FinalState1" (inside E2)

Relationships:
R1. Transition from E5 to E3 "T1"
R2. Transition from E3 to E6 "T2"
