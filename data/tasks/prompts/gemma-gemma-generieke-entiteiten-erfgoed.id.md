Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 9 hubungan.
Judul: Generieke Entiteiten Erfgoed

Elemen:
E1. BusinessObject "Auteur"
E2. Grouping "Generieke Entiteiten Erfgoed"
E3. BusinessObject "Historische Rol" (di dalam E2)
E4. BusinessObject "NatuurlijkPersoon"
E5. BusinessObject "Historisch Persoon" (di dalam E2)
E6. BusinessObject "Museumobject"
E7. BusinessObject "Tentoonstelling"
E8. BusinessObject "Erfgoed Object" (di dalam E2)
E9. BusinessObject "Archiefstuk"
E10. BusinessObject "Foto"
E11. BusinessObject "Video-opname"

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E8 "speelt rol in"
R2. Specialization dari E5 ke E4
R3. Specialization dari E6 ke E8
R4. Association dengan isDirected=true dari E6 ke E5 "heeft verbinding"
R5. Association dengan isDirected=true dari E7 ke E5 "is gewijd aan"
R6. Specialization dari E1 ke E5
R7. Association dengan isDirected=true dari E10 ke E8 "betreft"
R8. Association dengan isDirected=true dari E11 ke E8 "betreft"
R9. Specialization dari E9 ke E8
