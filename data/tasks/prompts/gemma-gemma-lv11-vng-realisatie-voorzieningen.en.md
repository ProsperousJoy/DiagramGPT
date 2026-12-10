Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 9 relationships.
Title: LV11 VNG Realisatie voorzieningen

Elements:
E1. BusinessService "Transparantie van de gemeentelijke softwaremarkt"
E2. BusinessService "Cocreatie en kennisdeling gemeentelijke standaarden en architectuur"
E3. BusinessService "Vergelijken prestaties van je gemeente met andere gemeenten"
E4. Grouping "VNG Realisatie gemeentelijke ondersteuning"
E5. ApplicationComponent "gemmaonline.nl" (inside E4)
E6. ApplicationComponent "Waarstaatjegemeente.nl" (inside E4)
E7. ApplicationComponent "Softwarecatalogus.nl" (inside E4)
E8. ApplicationService "Opvragen GEMMA applicatielandschap" (inside E4)
E9. Constraint "ArchiMate File Format" (inside E4)
E10. ApplicationService "Opvragen GEMMA referentiearchitectuur" (inside E4)
E11. ApplicationService "WSJG - Waar staat je gemeente" (inside E4)
E12. ApplicationComponent "Architectuur- en ontwerpcomponent"

Relationships:
R1. Realization from E6 to E11
R2. Realization from E6 to E3
R3. Realization from E7 to E8
R4. Realization from E7 to E1
R5. Realization from E5 to E10
R6. Realization from E5 to E2
R7. Realization from E8 to E9
R8. Realization from E10 to E9
R9. Realization from E12 to E9 "Aanbevolen"
