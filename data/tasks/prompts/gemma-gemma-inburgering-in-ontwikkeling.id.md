Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 14 hubungan.
Judul: Inburgering (In ontwikkeling)

Elemen:
E1. Grouping "Inburgering (In ontwikkeling)"
E2. BusinessObject "KNM?" (di dalam E1)
E3. BusinessObject "Leerroute" (di dalam E1)
E4. BusinessObject "PIP" (di dalam E1)
E5. BusinessObject "Brede Intake" (di dalam E1)
E6. BusinessObject "Gezinsmigrant en Overige migrant" (di dalam E1)
E7. BusinessObject "Examen" (di dalam E1)
E8. BusinessObject "Verblijfplaats AZC" (di dalam E1)
E9. BusinessObject "Inburgeringstraject" (di dalam E1)
E10. BusinessObject "MAP" (di dalam E1)
E11. BusinessObject "Inburgeraar" (di dalam E1)
E12. BusinessObject "Verblijfplaats" (di dalam E1)
E13. BusinessObject "Asielstatushouder" (di dalam E1)
E14. BusinessObject "PVT" (di dalam E1)
E15. BusinessObject "Vreemdeling" (di dalam E1)
E16. BusinessObject "NatuurlijkPersoon"
E17. BusinessObject "Gemeente"

Hubungan:
R1. Specialization dari E6 ke E11
R2. Specialization dari E11 ke E15
R3. Association dengan isDirected=true dari E9 ke E11 "Heeft"
R4. Association dengan isDirected=true dari E5 ke E9 "onderdeel van"
R5. Association dengan isDirected=true dari E7 ke E9 "Afgerond met"
R6. Association dengan isDirected=true dari E10 ke E9 "Onderdeel van"
R7. Association dengan isDirected=true dari E14 ke E9 "Onderdeel van"
R8. Association dengan isDirected=true dari E4 ke E5 "Leid tot"
R9. Specialization dari E13 ke E11
R10. Association dengan isDirected=true dari E13 ke E17 "is gekoppeld aan"
R11. Association dengan isDirected=true dari E13 ke E8 "verblijft"
R12. Association dengan isDirected=true dari E3 ke E4 "afgesproken in"
R13. Association dengan isDirected=true dari E2 ke E3 "Onderdeel van"
R14. Specialization dari E15 ke E16
