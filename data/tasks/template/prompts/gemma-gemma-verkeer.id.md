Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 4 hubungan.
Judul: Verkeer

Elemen:
E1. Grouping "Verkeer"
E2. BusinessObject "Medewerker"
E3. BusinessObject "Stremming" (di dalam E1)
E4. BusinessObject "Document"
E5. BusinessObject "Verkeersbesluit" (di dalam E1)
E6. BusinessObject "Strooiroute" (di dalam E1)
E7. BusinessObject "Sensor"
E8. BusinessObject "Verkeerstelling" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E4 "is vastgelegd in"
R2. Association dengan isDirected=true dari E2 ke E3 "ingevoerd door"
R3. Association dengan isDirected=true dari E2 ke E3 "gewijzigd door"
R4. Association dengan isDirected=true dari E7 ke E8 "gegenereerd door"
