Draw the following UML diagram in UML XMI. It has 6 elements and 8 relationships.
Title: StateMachineDiagram_WaterPhases

Elements:
E1. StateMachine "Water Phases"
E2. Region "Region1" (inside E1)
E3. State "Plasma" (inside E2)
E4. State "Water vapor" (inside E2)
E5. State "Ice or Frost" (inside E2)
E6. State "Liquid Water" (inside E2)

Relationships:
R1. Transition from E6 to E5 "freezing"
R2. Transition from E5 to E6 "melting"
R3. Transition from E4 to E5 "deposition"
R4. Transition from E5 to E4 "sublimation"
R5. Transition from E4 to E6 "condensation"
R6. Transition from E6 to E4 "vaporization"
R7. Transition from E4 to E3 "ionization"
R8. Transition from E3 to E4 "deionization"
