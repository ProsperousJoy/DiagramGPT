Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 21 relationships.
Title: LV04 LV-BAG view

Elements:
E1. BusinessService "Beschikbaarstellen adressen"
E2. ApplicationComponent "LV-BAG - Basisregistratie Adressen en Gebouwen"
E3. ApplicationService "Bijhouding BAG"
E4. ApplicationService "Bestandslevering BAG"
E5. ApplicationService "Raadplegen BAG"
E6. Constraint "BAG LV koppelvlak"
E7. Constraint "BAG Extract"
E8. Constraint "BAG Compact"
E9. Constraint "BAG Grondslagen Catalogus"
E10. Constraint "BAG Bevragen"
E11. ApplicationComponent "WOZ-taxatiecomponent"
E12. ApplicationComponent "WOZ-beheercomponent"
E13. ApplicationComponent "BAG-beheercomponent"

Relationships:
R1. Realization from E5 to E9
R2. Realization from E5 to E10
R3. Realization from E2 to E5
R4. Realization from E2 to E1
R5. Realization from E2 to E4
R6. Realization from E2 to E3
R7. Realization from E4 to E7
R8. Realization from E4 to E8
R9. Realization from E4 to E9
R10. Realization from E3 to E6
R11. Realization from E3 to E9
R12. Realization from E12 to E10 "Aanbevolen"
R13. Realization from E12 to E8 "Aanbevolen"
R14. Realization from E12 to E7 "Aanbevolen"
R15. Realization from E13 to E9 "Verplicht"
R16. Realization from E13 to E6 "Verplicht"
R17. Realization from E13 to E7 "Aanbevolen"
R18. Realization from E13 to E10 "Aanbevolen"
R19. Realization from E11 to E10 "Aanbevolen"
R20. Realization from E11 to E7 "Aanbevolen"
R21. Realization from E11 to E8 "Aanbevolen"
