Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 33 elements and 32 relationships.
Title: 14. Detail Servsního záznamu

Elements:
E1. Container "Aplikační vrstva"
E2. ApplicationService "Zapisování servisních záznamů"
E3. ApplicationService "Vyhledávání záznamů"
E4. ApplicationComponent "Běžný klient"
E5. DataObject "Databáze záznamů"
E6. DataObject "Provozní záznam"
E7. ApplicationFunction "Zapsání servisního záznamu" (inside E4)
E8. ApplicationFunction "Vyhledání záznamu" (inside E4)
E9. DataObject "Servisní záznam"
E10. ApplicationInterface "API rozhraní"
E11. Container "Technologická vrstva"
E12. TechnologyInterface "API rozhraní" (inside E11)
E13. Node "Uzel sítě" (inside E11)
E14. TechnologyProcess "Vyhledání existujícího uzlu grafu" (inside E13)
E15. TechnologyFunction "Předání dohledaného uzlu na výstup" (inside E14)
E16. TechnologyFunction "Vyhledání uzlu v grafu" (inside E14)
E17. AndJunction "Junction" (inside E14)
E18. TechnologyFunction "Vyhledání dokumentu v IPFS" (inside E14)
E19. Artifact "Potvrzený uzel grafu" (inside E11)
E20. Artifact "Distribuovaný orientovaný acyklický graf" (inside E11)
E21. Artifact "Nepotvrzený list grafu" (inside E11)
E22. TechnologyProcess "Zapsání nového listu grafu s dokumentem" (inside E13)
E23. TechnologyFunction "Propagace nového listu do sítě" (inside E22)
E24. TechnologyFunction "Vytvoření nového listu grafu" (inside E22)
E25. TechnologyFunction "Výběr kandidátů na rodičovské uzly" (inside E22)
E26. TechnologyFunction "Ověření rodičovských uzlů" (inside E22)
E27. TechnologyFunction "Podepsání nového listu grafu" (inside E22)
E28. TechnologyFunction "Uložení dokumentu do sítě IPFS" (inside E22)
E29. CommunicationNetwork "IPFS úložiště" (inside E11)
E30. Artifact "Dokument" (inside E11)
E31. Artifact "CID dokumentu" (inside E11)
E32. Device "Počítač" (inside E11)
E33. Artifact "Digitální podpis autora a časové razítko" (inside E11)

Relationships:
R1. Aggregation from E20 to E19
R2. Realization from E20 to E5
R3. Aggregation from E20 to E21
R4. Serving from E32 to E13
R5. Association from E30 to E31
R6. Serving from E29 to E28
R7. Access with accessType=Write from E29 to E30
R8. Serving from E29 to E18
R9. Composition from E13 to E12
R10. Access with accessType=Write from E26 to E19
R11. Triggering from E26 to E27
R12. Access with accessType=Write from E27 to E33
R13. Triggering from E27 to E23
R14. Access with accessType=Write from E23 to E21
R15. Access with accessType=Write from E24 to E31
R16. Triggering from E24 to E25
R17. Triggering from E25 to E26
R18. Access with accessType=Write from E25 to E21
R19. Triggering from E28 to E24
R20. Triggering from E17 to E15
R21. Triggering from E17 to E18
R22. Triggering from E18 to E15
R23. Triggering from E16 to E17
R24. Access with accessType=Write from E16 to E20
R25. Association from E33 to E32
R26. Realization from E12 to E10
R27. Aggregation from E5 to E9
R28. Aggregation from E5 to E6
R29. Access with accessType=Write from E4 to E5
R30. Composition from E4 to E10
R31. Realization from E7 to E2
R32. Realization from E8 to E3
