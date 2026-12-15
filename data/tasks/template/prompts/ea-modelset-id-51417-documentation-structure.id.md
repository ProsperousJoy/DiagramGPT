Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 9 hubungan.
Judul: Documentation structure

Elemen:
E1. Location "Github: ampersandtarski"
E2. Node "AmpersandTarski.github.io" (di dalam E1)
E3. Node "Ampersand" (di dalam E1)
E4. Node "prototype" (di dalam E1)
E5. Node "TheToolsWeUse" (di dalam E1)
E6. Product "./docs" (di dalam E4)
E7. Product "./" (di dalam E5)
E8. BusinessObject "sidebar.js" (di dalam E2)
E9. BusinessObject "sidebar.js (ampersand)" (di dalam E3)
E10. BusinessObject "sidebar.js (prototype)" (di dalam E4)
E11. BusinessObject "sidebar.js (the-tools-we-use)" (di dalam E5)
E12. DataObject ".md file" (di dalam E3)

Hubungan:
R1. Association dari E11 ke E8 "sub"
R2. Aggregation dari E7 ke E11
R3. Association dari E10 ke E8 "sub"
R4. Aggregation dari E6 ke E10
R5. Association dari E9 ke E8 "sub"
R6. Association dari E9 ke E12 "mentions"
R7. Aggregation dari E6 ke E9
R8. Aggregation dari E6 ke E12
R9. Aggregation dari E7 ke E8
