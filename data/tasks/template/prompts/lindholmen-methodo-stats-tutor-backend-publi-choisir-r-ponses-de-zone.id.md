Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: publi : Choisir réponses de zone

Elemen:
E1. Interaction "Choisir des réponses de zones"
E2. Lifeline "Teacher" (di dalam E1)
E3. Lifeline "System" (di dalam E1)
E4. CombinedFragment "CombinedFragment" (di dalam E1)
E5. InteractionOperand "InteractionOperand" (di dalam E4)

Hubungan:
R1. Message dengan messageSort=asynchCall dari E2 ke ? "Valider/annuler la zone"
R2. Message dengan messageSort=asynchCall dari E2 ke E3 "Selectionner une zone"
R3. Message dengan messageSort=asynchCall dari E2 ke E3 "Définir Vrai/faux"
R4. Message dengan messageSort=asynchCall dari E2 ke E3 "Définir Clair/vague"
