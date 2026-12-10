Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 3 hubungan.
Judul: Actief openbaarmaken

Elemen:
E1. BusinessFunction "Openbare informering"
E2. BusinessFunction "Actieve openbaarmaking van informatie" (di dalam E1)
E3. ApplicationService "Oninterpreteerbaar maken van niet-openbare informatie ('weglakken')" (di dalam E2)
E4. ApplicationService "Beheren van openbaar toegankelijk gepubliceerde informatie" (di dalam E2)
E5. ApplicationComponent "Anonimiseringscomponent" (di dalam E3)
E6. ApplicationService "Aantoonbaar maken authenticiteit van informatie" (di dalam E2)
E7. ApplicationService "Openbaar toegankelijk publiceren van informatie" (di dalam E2)
E8. ApplicationComponent "Openbare informatieportaalcomponent" (di dalam E7)
E9. Grouping "Generieke digitale infrastructuur (GDI)"
E10. Grouping "Dienstverlening" (di dalam E9)
E11. ApplicationComponent "GWV - Generieke Woo-voorziening" (di dalam E10)
E12. ApplicationInterface "Woo-harvester" (di dalam E11)
E13. ApplicationInterface "Woo-generieke aanlever API" (di dalam E11)
E14. ApplicationInterface "Woo-open raadsinformatie API" (di dalam E11)
E15. ApplicationInterface "open.overheid.nl (gebruikersinterface website)" (di dalam E11)
E16. ApplicationInterface "Beheerinterface voor bestuursorganen" (di dalam E11)

Hubungan:
R1. Serving dari E12 ke E8 "Aanbevolen"
R2. Serving dari E13 ke E8 "Aanbevolen"
R3. Serving dari E14 ke E8 "Aanbevolen"
