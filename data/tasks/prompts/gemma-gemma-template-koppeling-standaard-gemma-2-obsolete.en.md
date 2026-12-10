Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 11 relationships.
Title: Template koppeling standaard (GEMMA 2 obsolete)

Elements:
E1. Label "Externe koppeling met buitengemeentelijke voorziening"
E2. Label "Interne koppeling tussen referentiecomponenten"
E3. ApplicationComponent "Wmo-component"
E4. ApplicationComponent "WOZ-taxatiecomponent"
E5. ApplicationComponent "WOZ-voormeldingcomponent"
E6. Grouping "Eindproduct"
E7. Constraint "iWmo voor gemeenten 2.4"
E8. Constraint "StUF WOZ 03.13"
E9. Constraint "StUF WOZ"
E10. Constraint "iWmo voor gemeenten"
E11. Constraint "iWmo voor gemeenten 3.0"
E12. ApplicationService "Gegevensuitwisseling Wmo"
E13. ApplicationComponent "WOZ-beheercomponent"
E14. ApplicationComponent "GGK - Gemeentelijk Gegevensknooppunt"

Relationships:
R1. Realization from E13 to E9 "Verplicht"
R2. Realization from E4 to E9 "Verplicht"
R3. Realization from E5 to E9 "Verplicht"
R4. Specialization from E8 to E9
R5. Aggregation from E6 to E9
R6. Realization from E12 to E10
R7. Specialization from E11 to E10
R8. Realization from E3 to E10 "Verplicht"
R9. Specialization from E7 to E10
R10. Aggregation from E6 to E10
R11. Realization from E14 to E12
