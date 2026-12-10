Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 7 relationships.
Title: Profesionální létání

Elements:
E1. Grouping "Profesionální využití bezpilotních systémů"
E2. ApplicationInterface "Desktopová aplikace"
E3. ApplicationInterface "Mobilní aplikace"
E4. ApplicationComponent "Podpora bezpilotního systému"
E5. ApplicationComponent "Podpora pokročilých funkcí"
E6. ApplicationFunction "Plánování letových úloh" (inside E5)
E7. ApplicationFunction "Plánování trasy" (inside E6)
E8. ApplicationFunction "Plánování výškového profilu letu" (inside E6)
E9. Node "Palubní řídící jednotka"
E10. Node "Pozemní řídící jednotka"
E11. TechnologyFunction "Autopilot" (inside E9)
E12. TechnologyFunction "Řízení letových módů" (inside E10)
E13. ApplicationFunction "Sledování objektů" (inside E6)
E14. ApplicationFunction "Ovládání palubního příslušenství" (inside E6)
E15. TechnologyFunction "Řízení palubního příslušenství" (inside E9)
E16. TechnologyFunction "Ovládání palubního příslušenství" (inside E10)
E17. DataObject "Skripty letových úloh" (inside E6)

Relationships:
R1. Composition from E4 to E2
R2. Composition from E4 to E3
R3. Aggregation from E4 to E5
R4. Triggering from E6 to E11
R5. Triggering from E6 to E12
R6. Triggering from E14 to E15
R7. Triggering from E14 to E16
