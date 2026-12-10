Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 8 relationships.
Title: ZGW API referentiecomponenten als provider

Elements:
E1. ApplicationInterface "Zaken API"
E2. ApplicationComponent "Zaakregistratiecomponent"
E3. ApplicationInterface "Besluiten API"
E4. ApplicationComponent "Zaaktypecataloguscomponent"
E5. ApplicationInterface "Catalogi API"
E6. ApplicationComponent "Documentregistratiecomponent"
E7. ApplicationInterface "Documenten API"
E8. ApplicationInterface "Contactmomenten API"
E9. ApplicationComponent "Relatiebeheercomponent (CRM)"
E10. ApplicationInterface "Klanten API"
E11. ApplicationComponent "Notificatierouteringcomponent"
E12. ApplicationInterface "Notificaties API (aanbieden, routeren, abonneren)"
E13. ApplicationInterface "Notificaties API (ontvangen)"
E14. ApplicationInterface "Selectielijst API"
E15. ApplicationInterface "Verzoeken API"
E16. ApplicationInterface "Autorisaties API"
E17. ApplicationInterface "Referentielijsten en Selectielijst API"

Relationships:
R1. Composition from E2 to E3 "Verplicht"
R2. Composition from E2 to E1 "Verplicht"
R3. Composition from E4 to E5 "Verplicht"
R4. Composition from E6 to E7 "Verplicht"
R5. Composition from E9 to E10
R6. Composition from E9 to E8
R7. Composition from E11 to E12 "Verplicht"
R8. Composition from E11 to E13 "Verplicht"
