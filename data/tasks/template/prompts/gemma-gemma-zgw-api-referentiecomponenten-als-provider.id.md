Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 8 hubungan.
Judul: ZGW API referentiecomponenten als provider

Elemen:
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

Hubungan:
R1. Composition dari E2 ke E3 "Verplicht"
R2. Composition dari E2 ke E1 "Verplicht"
R3. Composition dari E4 ke E5 "Verplicht"
R4. Composition dari E6 ke E7 "Verplicht"
R5. Composition dari E9 ke E10
R6. Composition dari E9 ke E8
R7. Composition dari E11 ke E12 "Verplicht"
R8. Composition dari E11 ke E13 "Verplicht"
