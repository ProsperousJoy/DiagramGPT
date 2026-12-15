Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 10 hubungan.
Judul: Actief openbaarmaken met standaarden

Elemen:
E1. BusinessFunction "Openbare informering"
E2. BusinessFunction "Actieve openbaarmaking van informatie" (di dalam E1)
E3. ApplicationService "Oninterpreteerbaar maken van niet-openbare informatie ('weglakken')" (di dalam E2)
E4. ApplicationService "Openbaar toegankelijk publiceren van informatie" (di dalam E2)
E5. ApplicationComponent "Anonimiseringscomponent" (di dalam E3)
E6. ApplicationComponent "Openbare informatieportaalcomponent" (di dalam E4)
E7. Constraint "Digitoegankelijk" (di dalam E2)
E8. ApplicationService "Aantoonbaar maken authenticiteit van informatie" (di dalam E2)
E9. ApplicationService "Beheren van openbaar toegankelijk gepubliceerde informatie" (di dalam E2)
E10. Grouping "Generieke digitale infrastructuur (GDI)"
E11. Grouping "Dienstverlening" (di dalam E10)
E12. ApplicationInterface "Woo-harvester" (di dalam E11)
E13. Constraint "Woo-harvester standaard" (di dalam E11)
E14. ApplicationInterface "Woo-generieke aanlever API" (di dalam E11)
E15. Constraint "Woo-generieke aanlever API standaard" (di dalam E11)
E16. ApplicationInterface "Woo-open raadsinformatie API" (di dalam E11)
E17. Constraint "Woo-open raadsinformatie API standaard" (di dalam E11)
E18. ApplicationComponent "GWV - Generieke Woo-voorziening" (di dalam E11)
E19. ApplicationInterface "open.overheid.nl (gebruikersinterface website)" (di dalam E18)
E20. ApplicationInterface "Beheerinterface voor bestuursorganen" (di dalam E18)

Hubungan:
R1. Realization dari E6 ke E7 "Verplicht"
R2. Composition dari E18 ke E14
R3. Composition dari E18 ke E16
R4. Composition dari E18 ke E12
R5. Realization dari E16 ke E17
R6. Serving dari E16 ke E6 "Aanbevolen"
R7. Realization dari E12 ke E13
R8. Serving dari E12 ke E6 "Aanbevolen"
R9. Serving dari E14 ke E6 "Aanbevolen"
R10. Realization dari E14 ke E15
