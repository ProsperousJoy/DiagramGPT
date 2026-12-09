Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 21 relationships.
Title: LV02 Publiceren overheidsinformatie view

Elements:
E1. BusinessService "Geconsolideerde teksten digitaal ter beschikking te stellen"
E2. BusinessService "De wegwijzer naar informatie en diensten van alle overheden"
E3. ApplicationComponent "DROP - Decentrale Regelgeving en Officiële Publicaties"
E4. ApplicationComponent "Overheid.nl"
E5. ApplicationComponent "GVOP - Gemeenschappelijke voorziening Officiële Publicaties" (inside E3)
E6. ApplicationService "Invoeren decentrale regelgeving"
E7. ApplicationService "Publiceren decentrale regelgeving"
E8. ApplicationService "Registreren overheids producten en diensten"
E9. ApplicationComponent "Samenwerkende Catalogi verwijsregister"
E10. ApplicationService "Publiceren overheids producten en diensten"
E11. Constraint "OWMS"
E12. Constraint "IPMV"
E13. Constraint "Samenwerkende Catalogi"
E14. ApplicationComponent "Open-data-portaalcomponent"
E15. ApplicationComponent "Vergunning- Toezicht- Handhavingcomponent"
E16. ApplicationComponent "Producten-en-dienstencataloguscomponent"
E17. Constraint "Samenwerkende Catalogi 4.0"
E18. ApplicationComponent "Mijngemeentecomponent"
E19. ApplicationComponent "Webcontentpublicatie- en beheercomponent"

Relationships:
R1. Realization from E6 to E11
R2. Realization from E4 to E2
R3. Serving from E7 to E4
R4. Realization from E7 to E11
R5. Realization from E18 to E11 "Verplicht"
R6. Realization from E18 to E12 "Aanbevolen"
R7. Realization from E14 to E11 "Aanbevolen"
R8. Realization from E14 to E12 "Aanbevolen"
R9. Realization from E19 to E11 "Verplicht"
R10. Realization from E15 to E12 "Aanbevolen"
R11. Realization from E3 to E6
R12. Flow from E3 to E4
R13. Realization from E3 to E7
R14. Realization from E3 to E1
R15. Realization from E8 to E13
R16. Realization from E9 to E8
R17. Flow from E9 to E4
R18. Realization from E9 to E10
R19. Realization from E16 to E13 "Verplicht"
R20. Serving from E10 to E4
R21. Specialization from E17 to E13
