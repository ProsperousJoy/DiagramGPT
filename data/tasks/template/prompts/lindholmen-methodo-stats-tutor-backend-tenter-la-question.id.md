Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 8 elemen dan 3 hubungan.
Judul: Tenter la question

Elemen:
E1. Interaction "Tenter la question"
E2. Lifeline "User" (di dalam E1)
E3. Lifeline "System" (di dalam E1)
E4. CombinedFragment "CombinedFragment" (di dalam E1)
E5. InteractionOperand "InteractionOperand" (di dalam E4)
E6. InteractionUse "InteractionUse" (di dalam E5)
E7. InteractionOperand "InteractionOperand0" (di dalam E4)
E8. InteractionUse "InteractionUse" (di dalam E7)

Hubungan:
R1. Message dengan messageSort=asynchCall dari E2 ke E3 "Valider sa réponse"
R2. Message dengan messageSort=asynchCall dari E2 ke E3 "Demander ou pas de l'aide"
R3. Message dengan messageSort=asynchCall dari E3 ke E2 "Donner la note + correction"
