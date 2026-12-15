Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 13 hubungan.
Judul: Zaakregistratie- en afhandelcomponent interfaces zonder standaarden

Elemen:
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

Hubungan:
R1. Specialization dari E1 ke E3
R2. Specialization dari E2 ke E3
R3. Serving dari E6 ke E3 "Verplicht"
R4. Serving dari E4 ke E3 "Verplicht"
R5. Serving dari E5 ke E3 "Verplicht"
R6. Serving dari E7 ke E3 "Aanbevolen"
R7. Composition dari E8 ke E5 "Verplicht"
R8. Composition dari E8 ke E4 "Verplicht"
R9. Serving dari E9 ke E8 "Verplicht"
R10. Serving dari E9 ke E3 "Verplicht"
R11. Serving dari E11 ke E8 "Aanbevolen"
R12. Serving dari E11 ke E3 "Aanbevolen"
R13. Serving dari E10 ke E8 "Aanbevolen"
