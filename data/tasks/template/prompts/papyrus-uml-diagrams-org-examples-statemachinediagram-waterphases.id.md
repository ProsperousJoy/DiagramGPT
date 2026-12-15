Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 6 elemen dan 8 hubungan.
Judul: StateMachineDiagram_WaterPhases

Elemen:
E1. StateMachine "Water Phases"
E2. Region "Region1" (di dalam E1)
E3. State "Plasma" (di dalam E2)
E4. State "Water vapor" (di dalam E2)
E5. State "Ice or Frost" (di dalam E2)
E6. State "Liquid Water" (di dalam E2)

Hubungan:
R1. Transition dari E6 ke E5 "freezing"
R2. Transition dari E5 ke E6 "melting"
R3. Transition dari E4 ke E5 "deposition"
R4. Transition dari E5 ke E4 "sublimation"
R5. Transition dari E4 ke E6 "condensation"
R6. Transition dari E6 ke E4 "vaporization"
R7. Transition dari E4 ke E3 "ionization"
R8. Transition dari E3 ke E4 "deionization"
