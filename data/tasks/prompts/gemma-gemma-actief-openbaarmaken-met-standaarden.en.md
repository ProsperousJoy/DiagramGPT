Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 10 relationships.
Title: Actief openbaarmaken met standaarden

Elements:
E1. BusinessFunction "Openbare informering"
E2. BusinessFunction "Actieve openbaarmaking van informatie" (inside E1)
E3. ApplicationService "Oninterpreteerbaar maken van niet-openbare informatie ('weglakken')" (inside E2)
E4. ApplicationService "Openbaar toegankelijk publiceren van informatie" (inside E2)
E5. ApplicationComponent "Anonimiseringscomponent" (inside E3)
E6. ApplicationComponent "Openbare informatieportaalcomponent" (inside E4)
E7. Constraint "Digitoegankelijk" (inside E2)
E8. ApplicationService "Aantoonbaar maken authenticiteit van informatie" (inside E2)
E9. ApplicationService "Beheren van openbaar toegankelijk gepubliceerde informatie" (inside E2)
E10. Grouping "Generieke digitale infrastructuur (GDI)"
E11. Grouping "Dienstverlening" (inside E10)
E12. ApplicationInterface "Woo-harvester" (inside E11)
E13. Constraint "Woo-harvester standaard" (inside E11)
E14. ApplicationInterface "Woo-generieke aanlever API" (inside E11)
E15. Constraint "Woo-generieke aanlever API standaard" (inside E11)
E16. ApplicationInterface "Woo-open raadsinformatie API" (inside E11)
E17. Constraint "Woo-open raadsinformatie API standaard" (inside E11)
E18. ApplicationComponent "GWV - Generieke Woo-voorziening" (inside E11)
E19. ApplicationInterface "open.overheid.nl (gebruikersinterface website)" (inside E18)
E20. ApplicationInterface "Beheerinterface voor bestuursorganen" (inside E18)

Relationships:
R1. Realization from E6 to E7 "Verplicht"
R2. Composition from E18 to E14
R3. Composition from E18 to E16
R4. Composition from E18 to E12
R5. Realization from E16 to E17
R6. Serving from E16 to E6 "Aanbevolen"
R7. Realization from E12 to E13
R8. Serving from E12 to E6 "Aanbevolen"
R9. Serving from E14 to E6 "Aanbevolen"
R10. Realization from E14 to E15
