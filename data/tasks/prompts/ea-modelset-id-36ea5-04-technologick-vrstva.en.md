Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 30 relationships.
Title: 04. Technologická vrstva

Elements:
E1. TechnologyInterface "API rozhraní"
E2. Node "Uzel sítě"
E3. TechnologyEvent "1x měsíčně" (inside E2)
E4. TechnologyProcess "Vyhledání existujícího uzlu grafu" (inside E2)
E5. TechnologyProcess "Zapsání nového listu grafu s dokumentem" (inside E2)
E6. TechnologyFunction "Vyhledání uzlu v grafu" (inside E4)
E7. TechnologyFunction "Uložení dokumentu do sítě IPFS" (inside E5)
E8. TechnologyProcess "Zapsání nového listu grafu" (inside E2)
E9. TechnologyFunction "Vytvoření nového listu grafu" (inside E8)
E10. TechnologyFunction "Výběr kandidátů na rodičovské uzly" (inside E5)
E11. TechnologyFunction "Vyhledání dokumentu v IPFS" (inside E4)
E12. AndJunction "Junction" (inside E4)
E13. TechnologyFunction "Ověření rodičovských uzlů" (inside E8)
E14. TechnologyFunction "Podepsání nového listu grafu" (inside E8)
E15. TechnologyFunction "Předání dohledaného uzlu na výstup" (inside E4)
E16. TechnologyFunction "Propagace nového listu do sítě" (inside E8)
E17. Artifact "Digitální podpis autora a časové razítko"
E18. Device "Počítač"
E19. Artifact "Výpis z autodiagnostiky"
E20. Device "Automobil"
E21. Artifact "Digitální podpis auta a časové razítko"
E22. CommunicationNetwork "IPFS úložiště"
E23. Artifact "Dokument"
E24. Artifact "CID dokumentu"
E25. Artifact "Potvrzený uzel grafu"
E26. Artifact "Nepotvrzený list grafu"
E27. Artifact "Distribuovaný orientovaný acyklický graf"

Relationships:
R1. Composition from E2 to E1
R2. Triggering from E3 to E8
R3. Access with accessType=Write from E9 to E19
R4. Triggering from E9 to E10
R5. Access with accessType=Write from E14 to E21
R6. Triggering from E14 to E16
R7. Triggering from E10 to E13
R8. Access with accessType=Write from E10 to E26
R9. Access with accessType=Write from E13 to E25
R10. Triggering from E13 to E14
R11. Access with accessType=Write from E16 to E26
R12. Serving from E20 to E2
R13. Association from E21 to E20
R14. Association from E19 to E20
R15. Serving from E18 to E2
R16. Access with accessType=Write from E9 to E24
R17. Triggering from E7 to E9
R18. Access with accessType=Write from E14 to E17
R19. Access with accessType=Write from E6 to E27
R20. Triggering from E6 to E12
R21. Triggering from E11 to E15
R22. Triggering from E12 to E11
R23. Triggering from E12 to E15
R24. Association from E17 to E18
R25. Association from E23 to E24
R26. Access with accessType=Write from E22 to E23
R27. Serving from E22 to E7
R28. Serving from E22 to E11
R29. Aggregation from E27 to E26
R30. Aggregation from E27 to E25
