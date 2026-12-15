Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 5 elemen dan 5 hubungan.
Judul: sd inscription

Elemen:
E1. Interaction "s'inscrire"
E2. Lifeline "USER" (di dalam E1)
E3. Lifeline "SYSTEM" (di dalam E1)
E4. InteractionUse "Valider formulaire" (di dalam E1)
E5. InteractionUse "InteractionUse" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=asynchCall dari E2 ke E3 "appel page formulaire"
R2. Message dengan messageSort=asynchCall dari E3 ke E3 "isConnected() == false"
R3. Message dengan messageSort=asynchCall dari ? ke E2 "renvoie page formulaire"
R4. Message dengan messageSort=asynchCall dari E2 ke E3 "remplit formulaire"
R5. Message dengan messageSort=asynchCall dari E3 ke E2 "Envoie mail +password"
