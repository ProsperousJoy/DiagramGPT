Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 12 hubungan.
Judul: Name mappings

Elemen:
E1. Representation "Ampersand script 1"
E2. DataObject "Schema-1"
E3. ApplicationComponent "API-1"
E4. ApplicationFunction "Name mapping"
E5. ApplicationComponent "Dataset"
E6. Representation "Ampersand script 2"
E7. Representation "INCLUDES stmt" (di dalam E6)
E8. DataObject "Schema-2"
E9. ApplicationComponent "API-2"

Hubungan:
R1. Association dengan isDirected=true dari E5 ke E2 "satisfies"
R2. Association dengan isDirected=true dari E5 ke E8 "satisfies"
R3. Association dengan isDirected=true dari E4 ke E2 "maps-from"
R4. Association dengan isDirected=true dari E4 ke E8 "maps-to"
R5. Association dengan isDirected=true dari E4 ke E6 "source code"
R6. Association dengan isDirected=true dari E3 ke E5 "discloses"
R7. Association dengan isDirected=true dari E3 ke E2 "schema"
R8. Association dengan isDirected=true dari E1 ke E2 "schema"
R9. Association dengan isDirected=true dari E9 ke E8 "schema"
R10. Association dengan isDirected=true dari E9 ke E5 "discloses"
R11. Association dengan isDirected=true dari E6 ke E8 "schema"
R12. Association dengan isDirected=true dari E7 ke E1 "includes"
