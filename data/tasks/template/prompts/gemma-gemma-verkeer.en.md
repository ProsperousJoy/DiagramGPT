Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 4 relationships.
Title: Verkeer

Elements:
E1. Grouping "Verkeer"
E2. BusinessObject "Medewerker"
E3. BusinessObject "Stremming" (inside E1)
E4. BusinessObject "Document"
E5. BusinessObject "Verkeersbesluit" (inside E1)
E6. BusinessObject "Strooiroute" (inside E1)
E7. BusinessObject "Sensor"
E8. BusinessObject "Verkeerstelling" (inside E1)

Relationships:
R1. Association with isDirected=true from E5 to E4 "is vastgelegd in"
R2. Association with isDirected=true from E2 to E3 "ingevoerd door"
R3. Association with isDirected=true from E2 to E3 "gewijzigd door"
R4. Association with isDirected=true from E7 to E8 "gegenereerd door"
