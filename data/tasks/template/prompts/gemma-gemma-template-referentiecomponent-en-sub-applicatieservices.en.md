Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 15 relationships.
Title: Template referentiecomponent en sub-applicatieservices

Elements:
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

Relationships:
R1. Realization from E10 to E11
R2. Aggregation from E11 to E2
R3. Aggregation from E11 to E5
R4. Aggregation from E11 to E8
R5. Aggregation from E11 to E12
R6. Aggregation from E11 to E14
R7. Aggregation from E11 to E15
R8. Aggregation from E11 to E16
R9. Serving from E2 to E3
R10. Serving from E5 to E6
R11. Serving from E8 to E9
R12. Serving from E12 to E13
R13. Aggregation from E7 to E11
R14. Line from E1 to E3
R15. Line from E4 to E7
