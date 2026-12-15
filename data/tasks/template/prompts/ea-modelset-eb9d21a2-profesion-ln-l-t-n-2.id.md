Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 7 hubungan.
Judul: Profesionální létání

Elemen:
E1. Grouping "Profesionální využití bezpilotních systémů"
E2. ApplicationInterface "Desktopová aplikace"
E3. ApplicationInterface "Mobilní aplikace"
E4. ApplicationComponent "Podpora bezpilotního systému"
E5. ApplicationComponent "Podpora pokročilých funkcí"
E6. ApplicationFunction "Plánování letových úloh" (di dalam E5)
E7. ApplicationFunction "Plánování trasy" (di dalam E6)
E8. ApplicationFunction "Plánování výškového profilu letu" (di dalam E6)
E9. Node "Palubní řídící jednotka"
E10. Node "Pozemní řídící jednotka"
E11. TechnologyFunction "Autopilot" (di dalam E9)
E12. TechnologyFunction "Řízení letových módů" (di dalam E10)
E13. ApplicationFunction "Sledování objektů" (di dalam E6)
E14. ApplicationFunction "Ovládání palubního příslušenství" (di dalam E6)
E15. TechnologyFunction "Řízení palubního příslušenství" (di dalam E9)
E16. TechnologyFunction "Ovládání palubního příslušenství" (di dalam E10)
E17. DataObject "Skripty letových úloh" (di dalam E6)

Hubungan:
R1. Composition dari E4 ke E2
R2. Composition dari E4 ke E3
R3. Aggregation dari E4 ke E5
R4. Triggering dari E6 ke E11
R5. Triggering dari E6 ke E12
R6. Triggering dari E14 ke E15
R7. Triggering dari E14 ke E16
