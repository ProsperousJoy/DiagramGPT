Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 7 hubungan.
Judul: Monumenten

Elemen:
E1. Grouping "Monumenten"
E2. BusinessObject "Bouwactiviteit" (di dalam E1)
E3. BusinessObject "Bouwstijl" (di dalam E1)
E4. BusinessObject "Ambacht" (di dalam E1)
E5. BusinessObject "Beschermde Status" (di dalam E1)
E6. BusinessObject "OpenbareRuimte"
E7. BusinessObject "KadastraleOnroerendeZaak"
E8. BusinessObject "Pand"
E9. BusinessObject "Foto"

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E4 "monument ambacht"
R2. Association dengan isDirected=true dari E5 ke E6 "betreft"
R3. Association dengan isDirected=true dari E5 ke E3 "monument bouwstijl"
R4. Association dengan isDirected=true dari E5 ke E9 "monument fotos"
R5. Association dengan isDirected=true dari E5 ke E8 "betreft"
R6. Association dengan isDirected=true dari E5 ke E7 "betreft"
R7. Association dengan isDirected=true dari E5 ke E2 "monument bouwactiviteit"
