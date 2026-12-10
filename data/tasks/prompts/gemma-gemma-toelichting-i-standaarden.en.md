Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 19 relationships.
Title: Toelichting i-Standaarden

Elements:
E1. ApplicationComponent "Wmo-component"
E2. Constraint "iWmo voor gemeenten"
E3. ApplicationService "Gegevensuitwisseling Wmo"
E4. ApplicationComponent "Mijn PGB portaal"
E5. Constraint "iEb voor gemeenten"
E6. ApplicationService "Gegevensuitwisseling eigen bijdrage Wmo en Wtcg"
E7. ApplicationComponent "Inkoopcomponent"
E8. ApplicationComponent "GGK - Gemeentelijk Gegevensknooppunt"
E9. ApplicationService "Gegevensuitwisseling PGB"
E10. Constraint "iPgb voor gemeenten"
E11. ApplicationComponent "Innen eigen bijdrage Wmo en Wtcg (CAK)"
E12. ApplicationComponent "Jeugdzorgcomponent"
E13. Constraint "iJw voor gemeenten"
E14. ApplicationService "Gegevensuitwisseling jeugdhulp"

Relationships:
R1. Flow from E11 to E8
R2. Realization from E7 to E13 "Aanbevolen"
R3. Realization from E7 to E2 "Aanbevolen"
R4. Realization from E8 to E3
R5. Realization from E8 to E14
R6. Realization from E8 to E6
R7. Flow from E8 to E11
R8. Realization from E8 to E9
R9. Flow from E8 to E4
R10. Realization from E3 to E2
R11. Realization from E1 to E2 "Verplicht"
R12. Realization from E1 to E5 "Verplicht"
R13. Realization from E1 to E10 "Verplicht"
R14. Realization from E6 to E5
R15. Realization from E12 to E13 "Verplicht"
R16. Realization from E12 to E10 "Verplicht"
R17. Realization from E14 to E13
R18. Realization from E9 to E10
R19. Flow from E4 to E8
