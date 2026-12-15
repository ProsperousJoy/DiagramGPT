Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 27 elemen dan 30 hubungan.
Judul: 04. Technologická vrstva

Elemen:
E1. TechnologyInterface "API rozhraní"
E2. Node "Uzel sítě"
E3. TechnologyEvent "1x měsíčně" (di dalam E2)
E4. TechnologyProcess "Vyhledání existujícího uzlu grafu" (di dalam E2)
E5. TechnologyProcess "Zapsání nového listu grafu s dokumentem" (di dalam E2)
E6. TechnologyFunction "Vyhledání uzlu v grafu" (di dalam E4)
E7. TechnologyFunction "Uložení dokumentu do sítě IPFS" (di dalam E5)
E8. TechnologyProcess "Zapsání nového listu grafu" (di dalam E2)
E9. TechnologyFunction "Vytvoření nového listu grafu" (di dalam E8)
E10. TechnologyFunction "Výběr kandidátů na rodičovské uzly" (di dalam E5)
E11. TechnologyFunction "Vyhledání dokumentu v IPFS" (di dalam E4)
E12. AndJunction "Junction" (di dalam E4)
E13. TechnologyFunction "Ověření rodičovských uzlů" (di dalam E8)
E14. TechnologyFunction "Podepsání nového listu grafu" (di dalam E8)
E15. TechnologyFunction "Předání dohledaného uzlu na výstup" (di dalam E4)
E16. TechnologyFunction "Propagace nového listu do sítě" (di dalam E8)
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

Hubungan:
R1. Composition dari E2 ke E1
R2. Triggering dari E3 ke E8
R3. Access dengan accessType=Write dari E9 ke E19
R4. Triggering dari E9 ke E10
R5. Access dengan accessType=Write dari E14 ke E21
R6. Triggering dari E14 ke E16
R7. Triggering dari E10 ke E13
R8. Access dengan accessType=Write dari E10 ke E26
R9. Access dengan accessType=Write dari E13 ke E25
R10. Triggering dari E13 ke E14
R11. Access dengan accessType=Write dari E16 ke E26
R12. Serving dari E20 ke E2
R13. Association dari E21 ke E20
R14. Association dari E19 ke E20
R15. Serving dari E18 ke E2
R16. Access dengan accessType=Write dari E9 ke E24
R17. Triggering dari E7 ke E9
R18. Access dengan accessType=Write dari E14 ke E17
R19. Access dengan accessType=Write dari E6 ke E27
R20. Triggering dari E6 ke E12
R21. Triggering dari E11 ke E15
R22. Triggering dari E12 ke E11
R23. Triggering dari E12 ke E15
R24. Association dari E17 ke E18
R25. Association dari E23 ke E24
R26. Access dengan accessType=Write dari E22 ke E23
R27. Serving dari E22 ke E7
R28. Serving dari E22 ke E11
R29. Aggregation dari E27 ke E26
R30. Aggregation dari E27 ke E25
