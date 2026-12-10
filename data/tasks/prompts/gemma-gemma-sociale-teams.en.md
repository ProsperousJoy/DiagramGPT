Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 7 relationships.
Title: Sociale Teams

Elements:
E1. Grouping "Sociale Teams"
E2. BusinessObject "Caseaanmelding" (inside E1)
E3. BusinessObject "Clientbegeleider"
E4. BusinessObject "Behandeling" (inside E1)
E5. BusinessObject "SociaalTeamDossier" (inside E1)
E6. BusinessObject "Doelstelling" (inside E1)
E7. BusinessObject "Bijzonderheid" (inside E1)
E8. BusinessObject "Client"
E9. BusinessObject "Relatie"

Relationships:
R1. Association with isDirected=true from E5 to E4 "heeft behandeling"
R2. Association with isDirected=true from E5 to E9 "heeft betrokkenen"
R3. Association with isDirected=true from E5 to E6 "heeft doelstelling"
R4. Association with isDirected=true from E5 to E7 "heeft bijzonderheid"
R5. Association with isDirected=true from E5 to E2 "heeft aanmelding"
R6. Association with isDirected=true from E3 to E5 "heeft"
R7. Association with isDirected=true from E8 to E5 "heeft"
