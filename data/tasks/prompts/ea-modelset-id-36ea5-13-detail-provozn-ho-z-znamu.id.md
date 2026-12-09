Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 23 elemen dan 22 hubungan.
Judul: 13. Detail Provozního záznamu

Elemen:
E1. Container "Aplikační vrstva"
E2. ApplicationService "Zapisování provozních záznamů" (di dalam E1)
E3. ApplicationComponent "IoT klient" (di dalam E1)
E4. ApplicationFunction "Zapsání provozního záznamu" (di dalam E3)
E5. DataObject "Databáze záznamů" (di dalam E1)
E6. DataObject "Provozní záznam" (di dalam E1)
E7. ApplicationInterface "API rozhraní" (di dalam E1)
E8. Container "Technologická vrstva"
E9. TechnologyInterface "API rozhraní" (di dalam E8)
E10. Node "Uzel sítě" (di dalam E8)
E11. Artifact "Potvrzený uzel grafu" (di dalam E8)
E12. Artifact "Distribuovaný orientovaný acyklický graf" (di dalam E8)
E13. TechnologyProcess "Zapsání nového listu grafu" (di dalam E10)
E14. TechnologyEvent "1x měsíčně" (di dalam E10)
E15. TechnologyFunction "Vytvoření nového listu grafu" (di dalam E13)
E16. TechnologyFunction "Výběr kandidátů na rodičovské uzly" (di dalam E13)
E17. TechnologyFunction "Ověření rodičovských uzlů" (di dalam E13)
E18. TechnologyFunction "Podepsání nového listu grafu" (di dalam E13)
E19. TechnologyFunction "Propagace nového listu do sítě" (di dalam E13)
E20. Artifact "Nepotvrzený list grafu" (di dalam E8)
E21. Device "Automobil" (di dalam E8)
E22. Artifact "Výpis z autodiagnostiky" (di dalam E8)
E23. Artifact "Digitální podpis auta a časové razítko" (di dalam E8)

Hubungan:
R1. Serving dari E21 ke E10
R2. Realization dari E9 ke E7
R3. Composition dari E10 ke E9
R4. Triggering dari E14 ke E13
R5. Access dengan accessType=Write dari E15 ke E22
R6. Triggering dari E15 ke E16
R7. Access dengan accessType=Write dari E18 ke E23
R8. Triggering dari E18 ke E19
R9. Triggering dari E16 ke E17
R10. Access dengan accessType=Write dari E16 ke E20
R11. Access dengan accessType=Write dari E17 ke E11
R12. Triggering dari E17 ke E18
R13. Access dengan accessType=Write dari E19 ke E20
R14. Association dari E22 ke E21
R15. Realization dari E12 ke E5
R16. Aggregation dari E12 ke E20
R17. Aggregation dari E12 ke E11
R18. Association dari E23 ke E21
R19. Aggregation dari E5 ke E6
R20. Access dengan accessType=Write dari E3 ke E5
R21. Composition dari E3 ke E7
R22. Realization dari E4 ke E2
