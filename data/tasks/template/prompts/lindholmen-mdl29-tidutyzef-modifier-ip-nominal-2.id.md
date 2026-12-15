Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: Modifier IP - Nominal

Elemen:
E1. Interaction "résurection - nominal"
E2. Lifeline "ScreenCo" (di dalam E1)
E3. ActionExecutionSpecification "ActionExecSpec4" (di dalam E1)
E4. ActionExecutionSpecification "ActionExecSpec5" (di dalam E1)
E5. Lifeline (tanpa label) (di dalam E1)

Hubungan:
R1. Message dengan messageSort=asynchCall dari E5 ke E2 "ShowIPServ()"
R2. Message dengan messageSort=reply dari E2 ke E5 ""Affichage du champ""
R3. Message dengan messageSort=asynchCall dari E5 ke E2 "HideIPServ()"
R4. Message dengan messageSort=reply dari E2 ke E5 ""Cachage du champ""
