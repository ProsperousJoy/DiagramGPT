Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 12 hubungan.
Judul: LV01 BGT basisregistratie en SVB view

Elemen:
E1. BusinessService "Assembleren BGT aanleveringen van bronhouders"
E2. BusinessService "Beschikbaarstelllen grootschalige topografie Nederland"
E3. ApplicationService "Bijhouding BGT"
E4. ApplicationComponent "LV-BGT - Basisregistratie Grootschalige Topografie"
E5. ApplicationComponent "SVB-BGT services en portaal"
E6. ApplicationService "Aanleveringen BGT"
E7. Constraint "StUF Geo IMGeo"
E8. ApplicationComponent "BGT-beheercomponent"
E9. ApplicationComponent "Gegevensdistributiecomponent"
E10. ApplicationComponent "Gegevensmagazijncomponent"
E11. ApplicationComponent "BOR-component"
E12. ApplicationService "Inwinnen en verwerken van geometrische gegevens"
E13. ApplicationComponent "Geo-gegevens inwincomponent"

Hubungan:
R1. Realization dari E6 ke E7
R2. Realization dari E5 ke E6
R3. Realization dari E5 ke E1
R4. Realization dari E4 ke E2
R5. Realization dari E4 ke E3
R6. Realization dari E3 ke E7
R7. Serving dari E3 ke E5
R8. Realization dari E8 ke E7 "Verplicht"
R9. Realization dari E13 ke E12
R10. Realization dari E11 ke E7 "Verplicht"
R11. Realization dari E10 ke E7 "Verplicht"
R12. Realization dari E9 ke E7 "Aanbevolen"
