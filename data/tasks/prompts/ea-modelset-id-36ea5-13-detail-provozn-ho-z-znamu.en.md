Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 23 elements and 22 relationships.
Title: 13. Detail Provozního záznamu

Elements:
E1. Container "Aplikační vrstva"
E2. ApplicationService "Zapisování provozních záznamů" (inside E1)
E3. ApplicationComponent "IoT klient" (inside E1)
E4. ApplicationFunction "Zapsání provozního záznamu" (inside E3)
E5. DataObject "Databáze záznamů" (inside E1)
E6. DataObject "Provozní záznam" (inside E1)
E7. ApplicationInterface "API rozhraní" (inside E1)
E8. Container "Technologická vrstva"
E9. TechnologyInterface "API rozhraní" (inside E8)
E10. Node "Uzel sítě" (inside E8)
E11. Artifact "Potvrzený uzel grafu" (inside E8)
E12. Artifact "Distribuovaný orientovaný acyklický graf" (inside E8)
E13. TechnologyProcess "Zapsání nového listu grafu" (inside E10)
E14. TechnologyEvent "1x měsíčně" (inside E10)
E15. TechnologyFunction "Vytvoření nového listu grafu" (inside E13)
E16. TechnologyFunction "Výběr kandidátů na rodičovské uzly" (inside E13)
E17. TechnologyFunction "Ověření rodičovských uzlů" (inside E13)
E18. TechnologyFunction "Podepsání nového listu grafu" (inside E13)
E19. TechnologyFunction "Propagace nového listu do sítě" (inside E13)
E20. Artifact "Nepotvrzený list grafu" (inside E8)
E21. Device "Automobil" (inside E8)
E22. Artifact "Výpis z autodiagnostiky" (inside E8)
E23. Artifact "Digitální podpis auta a časové razítko" (inside E8)

Relationships:
R1. Serving from E21 to E10
R2. Realization from E9 to E7
R3. Composition from E10 to E9
R4. Triggering from E14 to E13
R5. Access with accessType=Write from E15 to E22
R6. Triggering from E15 to E16
R7. Access with accessType=Write from E18 to E23
R8. Triggering from E18 to E19
R9. Triggering from E16 to E17
R10. Access with accessType=Write from E16 to E20
R11. Access with accessType=Write from E17 to E11
R12. Triggering from E17 to E18
R13. Access with accessType=Write from E19 to E20
R14. Association from E22 to E21
R15. Realization from E12 to E5
R16. Aggregation from E12 to E20
R17. Aggregation from E12 to E11
R18. Association from E23 to E21
R19. Aggregation from E5 to E6
R20. Access with accessType=Write from E3 to E5
R21. Composition from E3 to E7
R22. Realization from E4 to E2
