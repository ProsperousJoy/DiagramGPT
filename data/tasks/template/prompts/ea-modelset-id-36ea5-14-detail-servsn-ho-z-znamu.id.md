Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 33 elemen dan 32 hubungan.
Judul: 14. Detail Servsního záznamu

Elemen:
E1. Container "Aplikační vrstva"
E2. ApplicationService "Zapisování servisních záznamů"
E3. ApplicationService "Vyhledávání záznamů"
E4. ApplicationComponent "Běžný klient"
E5. DataObject "Databáze záznamů"
E6. DataObject "Provozní záznam"
E7. ApplicationFunction "Zapsání servisního záznamu" (di dalam E4)
E8. ApplicationFunction "Vyhledání záznamu" (di dalam E4)
E9. DataObject "Servisní záznam"
E10. ApplicationInterface "API rozhraní"
E11. Container "Technologická vrstva"
E12. TechnologyInterface "API rozhraní" (di dalam E11)
E13. Node "Uzel sítě" (di dalam E11)
E14. TechnologyProcess "Vyhledání existujícího uzlu grafu" (di dalam E13)
E15. TechnologyFunction "Předání dohledaného uzlu na výstup" (di dalam E14)
E16. TechnologyFunction "Vyhledání uzlu v grafu" (di dalam E14)
E17. AndJunction "Junction" (di dalam E14)
E18. TechnologyFunction "Vyhledání dokumentu v IPFS" (di dalam E14)
E19. Artifact "Potvrzený uzel grafu" (di dalam E11)
E20. Artifact "Distribuovaný orientovaný acyklický graf" (di dalam E11)
E21. Artifact "Nepotvrzený list grafu" (di dalam E11)
E22. TechnologyProcess "Zapsání nového listu grafu s dokumentem" (di dalam E13)
E23. TechnologyFunction "Propagace nového listu do sítě" (di dalam E22)
E24. TechnologyFunction "Vytvoření nového listu grafu" (di dalam E22)
E25. TechnologyFunction "Výběr kandidátů na rodičovské uzly" (di dalam E22)
E26. TechnologyFunction "Ověření rodičovských uzlů" (di dalam E22)
E27. TechnologyFunction "Podepsání nového listu grafu" (di dalam E22)
E28. TechnologyFunction "Uložení dokumentu do sítě IPFS" (di dalam E22)
E29. CommunicationNetwork "IPFS úložiště" (di dalam E11)
E30. Artifact "Dokument" (di dalam E11)
E31. Artifact "CID dokumentu" (di dalam E11)
E32. Device "Počítač" (di dalam E11)
E33. Artifact "Digitální podpis autora a časové razítko" (di dalam E11)

Hubungan:
R1. Aggregation dari E20 ke E19
R2. Realization dari E20 ke E5
R3. Aggregation dari E20 ke E21
R4. Serving dari E32 ke E13
R5. Association dari E30 ke E31
R6. Serving dari E29 ke E28
R7. Access dengan accessType=Write dari E29 ke E30
R8. Serving dari E29 ke E18
R9. Composition dari E13 ke E12
R10. Access dengan accessType=Write dari E26 ke E19
R11. Triggering dari E26 ke E27
R12. Access dengan accessType=Write dari E27 ke E33
R13. Triggering dari E27 ke E23
R14. Access dengan accessType=Write dari E23 ke E21
R15. Access dengan accessType=Write dari E24 ke E31
R16. Triggering dari E24 ke E25
R17. Triggering dari E25 ke E26
R18. Access dengan accessType=Write dari E25 ke E21
R19. Triggering dari E28 ke E24
R20. Triggering dari E17 ke E15
R21. Triggering dari E17 ke E18
R22. Triggering dari E18 ke E15
R23. Triggering dari E16 ke E17
R24. Access dengan accessType=Write dari E16 ke E20
R25. Association dari E33 ke E32
R26. Realization dari E12 ke E10
R27. Aggregation dari E5 ke E9
R28. Aggregation dari E5 ke E6
R29. Access dengan accessType=Write dari E4 ke E5
R30. Composition dari E4 ke E10
R31. Realization dari E7 ke E2
R32. Realization dari E8 ke E3
