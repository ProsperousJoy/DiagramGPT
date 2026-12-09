Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 13 hubungan.
Judul: Generiek

Elemen:
E1. Grouping "Generiek"
E2. BusinessObject "Beschermde Status"
E3. BusinessObject "Foto" (di dalam E1)
E4. BusinessObject "Erfgoed Object"
E5. BusinessObject "VTH-Melding"
E6. BusinessObject "Verzoek"
E7. BusinessObject "Juridische Regel"
E8. BusinessObject "Activiteit"
E9. BusinessObject "Gebiedsaanwijzing"
E10. BusinessObject "Locatie" (di dalam E1)
E11. BusinessObject "Projectlocatie"
E12. BusinessObject "Normwaarde"
E13. BusinessObject "Toepasbare Regel"
E14. BusinessObject "Vergadering"
E15. BusinessObject "Video-opname" (di dalam E1)
E16. BusinessObject "Agendapunt"

Hubungan:
R1. Association dengan isDirected=true dari E3 ke E4 "betreft"
R2. Association dengan isDirected=true dari E15 ke E16 "betreft"
R3. Association dengan isDirected=true dari E15 ke E4 "betreft"
R4. Association dengan isDirected=true dari E2 ke E3 "monument fotos"
R5. Association dengan isDirected=true dari E5 ke E3 "heeft"
R6. Association dengan isDirected=true dari E6 ke E10 "betreft"
R7. Association dengan isDirected=true dari E7 ke E10 "werkingsgebied"
R8. Association dengan isDirected=true dari E8 ke E10 "is verbonden met"
R9. Association dengan isDirected=true dari E9 ke E10 "verwijst naar"
R10. Association dengan isDirected=true dari E11 ke E10 "betreft"
R11. Association dengan isDirected=true dari E12 ke E10 "geldt voor"
R12. Association dengan isDirected=true dari E13 ke E10 "betreft"
R13. Association dengan isDirected=true dari E14 ke E15 "betreft"
