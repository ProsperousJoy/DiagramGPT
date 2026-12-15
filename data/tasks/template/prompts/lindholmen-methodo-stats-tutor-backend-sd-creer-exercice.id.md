Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 5 elemen dan 3 hubungan.
Judul: sd creer exercice

Elemen:
E1. Interaction "Création exercice"
E2. Lifeline "Teacher" (di dalam E1)
E3. Lifeline "System" (di dalam E1)
E4. InteractionUse "Creer exercice" (di dalam E1)
E5. InteractionUse "InteractionUse" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=asynchCall dari E2 ke E3 "CreerExercice()"
R2. Message dengan messageSort=asynchCall dari E2 ke E3 "testerExercice()"
R3. Message dengan messageSort=asynchCall dari E2 ke E3 "FinaliserExercice()"
