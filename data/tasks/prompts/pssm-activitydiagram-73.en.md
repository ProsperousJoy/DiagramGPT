Draw the following UML diagram in UML XMI. It has 4 elements and 1 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "entry"
E2. CallBehaviorAction "call('S1.1_Entry')" (inside E1)
E3. InputPin "data" (inside E2)
E4. ActivityParameterNode "Input('data')" (inside E1)

Relationships:
R1. ObjectFlow from E4 to E3
