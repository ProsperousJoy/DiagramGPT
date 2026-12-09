Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 9 hubungan.
Judul: LV11 VNG Realisatie voorzieningen

Elemen:
E1. BusinessService "Transparantie van de gemeentelijke softwaremarkt"
E2. BusinessService "Cocreatie en kennisdeling gemeentelijke standaarden en architectuur"
E3. BusinessService "Vergelijken prestaties van je gemeente met andere gemeenten"
E4. Grouping "VNG Realisatie gemeentelijke ondersteuning"
E5. ApplicationComponent "gemmaonline.nl" (di dalam E4)
E6. ApplicationComponent "Waarstaatjegemeente.nl" (di dalam E4)
E7. ApplicationComponent "Softwarecatalogus.nl" (di dalam E4)
E8. ApplicationService "Opvragen GEMMA applicatielandschap" (di dalam E4)
E9. Constraint "ArchiMate File Format" (di dalam E4)
E10. ApplicationService "Opvragen GEMMA referentiearchitectuur" (di dalam E4)
E11. ApplicationService "WSJG - Waar staat je gemeente" (di dalam E4)
E12. ApplicationComponent "Architectuur- en ontwerpcomponent"

Hubungan:
R1. Realization dari E6 ke E11
R2. Realization dari E6 ke E3
R3. Realization dari E7 ke E8
R4. Realization dari E7 ke E1
R5. Realization dari E5 ke E10
R6. Realization dari E5 ke E2
R7. Realization dari E8 ke E9
R8. Realization dari E10 ke E9
R9. Realization dari E12 ke E9 "Aanbevolen"
