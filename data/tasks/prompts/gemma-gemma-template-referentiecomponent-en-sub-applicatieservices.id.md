Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 15 hubungan.
Judul: Template referentiecomponent en sub-applicatieservices

Elemen:
E1. Label "Plek van de inkomenscomponent op de bedrijfsfunctie views"
E2. ApplicationService "Beheren van inkomensbeslaglegging derden"
E3. BusinessFunction "Inkomensbeslaglegging derden"
E4. Label "Plek van de inkomenscomponent op de applicatieservice views"
E5. ApplicationService "Beheren van uitvoering instrumenten"
E6. BusinessFunction "Uitvoering instrumenten"
E7. Grouping "Sociaal domein applicatieservices voor gemeente"
E8. ApplicationService "Beheren van de besluitvorming levensonderhoud"
E9. BusinessFunction "Besluitvorming levensonderhoud"
E10. ApplicationComponent "Inkomenscomponent"
E11. ApplicationService "Beheren van levensonderhoud en inkomensondersteuning"
E12. ApplicationService "Beheren van leveren inkomensondersteuning"
E13. BusinessFunction "Inkomensondersteuning"
E14. ApplicationService "Beheren van signaleringen en taken"
E15. ApplicationService "Collectief beheren van levensonderhoud en inkomensondersteuning"
E16. ApplicationService "Verantwoorden levensonderhoud en inkomensondersteuning"

Hubungan:
R1. Realization dari E10 ke E11
R2. Aggregation dari E11 ke E2
R3. Aggregation dari E11 ke E5
R4. Aggregation dari E11 ke E8
R5. Aggregation dari E11 ke E12
R6. Aggregation dari E11 ke E14
R7. Aggregation dari E11 ke E15
R8. Aggregation dari E11 ke E16
R9. Serving dari E2 ke E3
R10. Serving dari E5 ke E6
R11. Serving dari E8 ke E9
R12. Serving dari E12 ke E13
R13. Aggregation dari E7 ke E11
R14. Line dari E1 ke E3
R15. Line dari E4 ke E7
