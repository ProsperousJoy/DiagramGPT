Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 13 relationships.
Title: Generiek

Elements:
E1. Grouping "Generiek"
E2. BusinessObject "Beschermde Status"
E3. BusinessObject "Foto" (inside E1)
E4. BusinessObject "Erfgoed Object"
E5. BusinessObject "VTH-Melding"
E6. BusinessObject "Verzoek"
E7. BusinessObject "Juridische Regel"
E8. BusinessObject "Activiteit"
E9. BusinessObject "Gebiedsaanwijzing"
E10. BusinessObject "Locatie" (inside E1)
E11. BusinessObject "Projectlocatie"
E12. BusinessObject "Normwaarde"
E13. BusinessObject "Toepasbare Regel"
E14. BusinessObject "Vergadering"
E15. BusinessObject "Video-opname" (inside E1)
E16. BusinessObject "Agendapunt"

Relationships:
R1. Association with isDirected=true from E3 to E4 "betreft"
R2. Association with isDirected=true from E15 to E16 "betreft"
R3. Association with isDirected=true from E15 to E4 "betreft"
R4. Association with isDirected=true from E2 to E3 "monument fotos"
R5. Association with isDirected=true from E5 to E3 "heeft"
R6. Association with isDirected=true from E6 to E10 "betreft"
R7. Association with isDirected=true from E7 to E10 "werkingsgebied"
R8. Association with isDirected=true from E8 to E10 "is verbonden met"
R9. Association with isDirected=true from E9 to E10 "verwijst naar"
R10. Association with isDirected=true from E11 to E10 "betreft"
R11. Association with isDirected=true from E12 to E10 "geldt voor"
R12. Association with isDirected=true from E13 to E10 "betreft"
R13. Association with isDirected=true from E14 to E15 "betreft"
