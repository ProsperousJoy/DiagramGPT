Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 7 relationships.
Title: Bouwstandaarden in de GEMMA

Elements:
E1. Constraint "VISI"
E2. Constraint "IFC"
E3. Constraint "NLCS"
E4. Constraint "VISI 1.2" (inside E1)
E5. Constraint "VISI 1.3" (inside E1)
E6. Constraint "IFC 2x3 TC1" (inside E2)
E7. Constraint "NLCS (actueel)" (inside E3)
E8. Constraint "IFC IFC4" (inside E2)
E9. Constraint "VISI 1.4" (inside E1)
E10. ApplicationComponent "Projectmanagementcomponent"
E11. ApplicationComponent "Vergunning- Toezicht- Handhavingcomponent"
E12. ApplicationComponent "Gebouwinstallatiecomponent"
E13. ApplicationComponent "BOR-component"
E14. ApplicationComponent "Digitaal ontwerpencomponent"

Relationships:
R1. Realization from E10 to E1 "Aanbevolen"
R2. Realization from E11 to E1 "Aanbevolen"
R3. Realization from E11 to E2 "Aanbevolen"
R4. Realization from E14 to E2 "Aanbevolen"
R5. Realization from E14 to E3 "Verplicht"
R6. Realization from E12 to E2 "Aanbevolen"
R7. Realization from E13 to E2 "Aanbevolen"
