Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 16 hubungan.
Judul: Parkeren

Elemen:
E1. BusinessObject "Object"
E2. BusinessObject "Medewerker"
E3. Grouping "Parkeren"
E4. BusinessObject "Parkeergarage" (di dalam E3)
E5. BusinessObject "Naheffing" (di dalam E3)
E6. BusinessObject "Parkeerscan" (di dalam E3)
E7. BusinessObject "Voertuig" (di dalam E3)
E8. BusinessObject "Parkeervlak" (di dalam E3)
E9. BusinessObject "Belprovider" (di dalam E3)
E10. BusinessObject "Parkeerrecht" (di dalam E3)
E11. BusinessObject "Parkeervergunning" (di dalam E3)
E12. BusinessObject "Parkeerzone" (di dalam E3)
E13. BusinessObject "Rechtspersoon"
E14. BusinessObject "Ingezetene"
E15. BusinessObject "Leverancier"

Hubungan:
R1. Specialization dari E4 ke E12
R2. Association dengan isDirected=true dari E12 ke E8 "bevat"
R3. Association dengan isDirected=true dari E6 ke E10 "verificatie"
R4. Association dengan isDirected=true dari E6 ke E8 "betreft"
R5. Association dengan isDirected=true dari E6 ke E5 "komt voort uit"
R6. Association dengan isDirected=true dari E6 ke E2 "uitgevoerd door"
R7. Association dengan isDirected=true dari E6 ke E7 "betreft"
R8. Association dengan isDirected=true dari E10 ke E9 "leverancier"
R9. Association dengan isDirected=true dari E10 ke E7 "betreft"
R10. Association dengan isDirected=true dari E10 ke E12 "betreft"
R11. Specialization dari E9 ke E15
R12. Association dengan isDirected=true dari E11 ke E14
R13. Association dengan isDirected=true dari E11 ke E12 "geldig voor"
R14. Association dengan isDirected=true dari E11 ke E13 "houder"
R15. Association dengan isDirected=true dari E11 ke E10 "resulteert"
R16. Association dengan isDirected=true dari E1 ke E7 "is"
