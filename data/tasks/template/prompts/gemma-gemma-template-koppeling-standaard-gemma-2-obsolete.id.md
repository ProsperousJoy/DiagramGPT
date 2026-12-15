Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 11 hubungan.
Judul: Template koppeling standaard (GEMMA 2 obsolete)

Elemen:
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

Hubungan:
R1. Realization dari E13 ke E9 "Verplicht"
R2. Realization dari E4 ke E9 "Verplicht"
R3. Realization dari E5 ke E9 "Verplicht"
R4. Specialization dari E8 ke E9
R5. Aggregation dari E6 ke E9
R6. Realization dari E12 ke E10
R7. Specialization dari E11 ke E10
R8. Realization dari E3 ke E10 "Verplicht"
R9. Specialization dari E7 ke E10
R10. Aggregation dari E6 ke E10
R11. Realization dari E14 ke E12
