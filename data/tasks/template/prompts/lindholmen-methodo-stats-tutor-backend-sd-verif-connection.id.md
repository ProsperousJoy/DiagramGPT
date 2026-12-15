Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 6 elemen dan 3 hubungan.
Judul: sd verif connection

Elemen:
E1. Interaction "Traiter la connection"
E2. Lifeline "System" (di dalam E1)
E3. Lifeline "BDD" (di dalam E1)
E4. Lifeline "USER" (di dalam E1)
E5. InteractionUse "InteractionUse" (di dalam E1)
E6. InteractionUse "Déconnecter User" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=asynchCall dari E2 ke E3 "valid info connection"
R2. Message dengan messageSort=asynchCall dari E2 ke E2 "détruireSession()"
R3. Message dengan messageSort=asynchCall dari E2 ke E4 "rediriger vers accueil"
