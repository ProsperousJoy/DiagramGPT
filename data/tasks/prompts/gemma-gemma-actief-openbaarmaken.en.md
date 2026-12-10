Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 3 relationships.
Title: Actief openbaarmaken

Elements:
E1. BusinessFunction "Openbare informering"
E2. BusinessFunction "Actieve openbaarmaking van informatie" (inside E1)
E3. ApplicationService "Oninterpreteerbaar maken van niet-openbare informatie ('weglakken')" (inside E2)
E4. ApplicationService "Beheren van openbaar toegankelijk gepubliceerde informatie" (inside E2)
E5. ApplicationComponent "Anonimiseringscomponent" (inside E3)
E6. ApplicationService "Aantoonbaar maken authenticiteit van informatie" (inside E2)
E7. ApplicationService "Openbaar toegankelijk publiceren van informatie" (inside E2)
E8. ApplicationComponent "Openbare informatieportaalcomponent" (inside E7)
E9. Grouping "Generieke digitale infrastructuur (GDI)"
E10. Grouping "Dienstverlening" (inside E9)
E11. ApplicationComponent "GWV - Generieke Woo-voorziening" (inside E10)
E12. ApplicationInterface "Woo-harvester" (inside E11)
E13. ApplicationInterface "Woo-generieke aanlever API" (inside E11)
E14. ApplicationInterface "Woo-open raadsinformatie API" (inside E11)
E15. ApplicationInterface "open.overheid.nl (gebruikersinterface website)" (inside E11)
E16. ApplicationInterface "Beheerinterface voor bestuursorganen" (inside E11)

Relationships:
R1. Serving from E12 to E8 "Aanbevolen"
R2. Serving from E13 to E8 "Aanbevolen"
R3. Serving from E14 to E8 "Aanbevolen"
