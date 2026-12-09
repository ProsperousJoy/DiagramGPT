Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 12 relationships.
Title: LV01 BGT basisregistratie en SVB view

Elements:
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

Relationships:
R1. Realization from E6 to E7
R2. Realization from E5 to E6
R3. Realization from E5 to E1
R4. Realization from E4 to E2
R5. Realization from E4 to E3
R6. Realization from E3 to E7
R7. Serving from E3 to E5
R8. Realization from E8 to E7 "Verplicht"
R9. Realization from E13 to E12
R10. Realization from E11 to E7 "Verplicht"
R11. Realization from E10 to E7 "Verplicht"
R12. Realization from E9 to E7 "Aanbevolen"
