Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 7 hubungan.
Judul: Sociale Teams

Elemen:
E1. Grouping "Sociale Teams"
E2. BusinessObject "Caseaanmelding" (di dalam E1)
E3. BusinessObject "Clientbegeleider"
E4. BusinessObject "Behandeling" (di dalam E1)
E5. BusinessObject "SociaalTeamDossier" (di dalam E1)
E6. BusinessObject "Doelstelling" (di dalam E1)
E7. BusinessObject "Bijzonderheid" (di dalam E1)
E8. BusinessObject "Client"
E9. BusinessObject "Relatie"

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E4 "heeft behandeling"
R2. Association dengan isDirected=true dari E5 ke E9 "heeft betrokkenen"
R3. Association dengan isDirected=true dari E5 ke E6 "heeft doelstelling"
R4. Association dengan isDirected=true dari E5 ke E7 "heeft bijzonderheid"
R5. Association dengan isDirected=true dari E5 ke E2 "heeft aanmelding"
R6. Association dengan isDirected=true dari E3 ke E5 "heeft"
R7. Association dengan isDirected=true dari E8 ke E5 "heeft"
