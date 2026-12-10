Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 7 relationships.
Title: Monumenten

Elements:
E1. Grouping "Monumenten"
E2. BusinessObject "Bouwactiviteit" (inside E1)
E3. BusinessObject "Bouwstijl" (inside E1)
E4. BusinessObject "Ambacht" (inside E1)
E5. BusinessObject "Beschermde Status" (inside E1)
E6. BusinessObject "OpenbareRuimte"
E7. BusinessObject "KadastraleOnroerendeZaak"
E8. BusinessObject "Pand"
E9. BusinessObject "Foto"

Relationships:
R1. Association with isDirected=true from E5 to E4 "monument ambacht"
R2. Association with isDirected=true from E5 to E6 "betreft"
R3. Association with isDirected=true from E5 to E3 "monument bouwstijl"
R4. Association with isDirected=true from E5 to E9 "monument fotos"
R5. Association with isDirected=true from E5 to E8 "betreft"
R6. Association with isDirected=true from E5 to E7 "betreft"
R7. Association with isDirected=true from E5 to E2 "monument bouwactiviteit"
