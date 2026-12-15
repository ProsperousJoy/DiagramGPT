Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 14 relationships.
Title: Zaakafhandelcomponent interfaces

Elements:
E1. ApplicationComponent "Generiek zaakafhandelcomponent"
E2. ApplicationComponent "Specifiek zaakafhandelcomponent"
E3. Container "Realisatie-relaties voor SWC. Overbodig zodra de GEMMA wiki import deze kan afleiden uit de interface relaties."
E4. ApplicationComponent "Zaakafhandelcomponent"
E5. Constraint "Zaken API-standaard"
E6. Constraint "Catalogi API-standaard"
E7. Constraint "Documenten API-standaard"
E8. ApplicationInterface "Zaken API"
E9. ApplicationInterface "Catalogi API"
E10. ApplicationInterface "Documenten API"
E11. Constraint "Besluiten API-standaard" (inside E3)
E12. Constraint "Autorisaties API-standaard" (inside E3)
E13. Constraint "Notificaties API-standaard (ontvangen)" (inside E3)
E14. ApplicationInterface "Besluiten API"
E15. ApplicationInterface "Autorisaties API"
E16. ApplicationInterface "Notificaties API (ontvangen)"

Relationships:
R1. Specialization from E1 to E4
R2. Realization from E4 to E13 "Aanbevolen"
R3. Realization from E4 to E5 "Verplicht"
R4. Realization from E4 to E11 "Verplicht"
R5. Realization from E4 to E12 "Aanbevolen"
R6. Realization from E4 to E6 "Verplicht"
R7. Realization from E4 to E7 "Verplicht"
R8. Specialization from E2 to E4
R9. Serving from E15 to E4 "Aanbevolen"
R10. Serving from E10 to E4 "Verplicht"
R11. Serving from E8 to E4 "Verplicht"
R12. Serving from E14 to E4 "Verplicht"
R13. Serving from E9 to E4 "Verplicht"
R14. Serving from E16 to E4 "Aanbevolen"
