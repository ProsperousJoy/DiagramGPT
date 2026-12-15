Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 13 relationships.
Title: Zaakregistratie- en afhandelcomponent interfaces zonder standaarden

Elements:
E1. ApplicationComponent "Generiek zaakafhandelcomponent"
E2. ApplicationComponent "Specifiek zaakafhandelcomponent"
E3. ApplicationComponent "Zaakafhandelcomponent"
E4. ApplicationInterface "Zaken API"
E5. ApplicationInterface "Besluiten API"
E6. ApplicationInterface "Documenten API"
E7. ApplicationInterface "Notificaties API (ontvangen)"
E8. ApplicationComponent "Zaakregistratiecomponent"
E9. ApplicationInterface "Catalogi API"
E10. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E11. ApplicationInterface "Autorisaties API"

Relationships:
R1. Specialization from E1 to E3
R2. Specialization from E2 to E3
R3. Serving from E6 to E3 "Verplicht"
R4. Serving from E4 to E3 "Verplicht"
R5. Serving from E5 to E3 "Verplicht"
R6. Serving from E7 to E3 "Aanbevolen"
R7. Composition from E8 to E5 "Verplicht"
R8. Composition from E8 to E4 "Verplicht"
R9. Serving from E9 to E8 "Verplicht"
R10. Serving from E9 to E3 "Verplicht"
R11. Serving from E11 to E8 "Aanbevolen"
R12. Serving from E11 to E3 "Aanbevolen"
R13. Serving from E10 to E8 "Aanbevolen"
