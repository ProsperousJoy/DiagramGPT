Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 73 elemen dan 79 hubungan.
Judul: 01. Přehled architektury

Elemen:
E1. Container "Business architektura"
E2. BusinessRole "Automobil" (di dalam E1)
E3. BusinessRole "Řidič" (di dalam E1)
E4. BusinessRole "Vlastník" (di dalam E1)
E5. BusinessRole "Autoservis" (di dalam E1)
E6. BusinessRole "Automobilka" (di dalam E1)
E7. BusinessRole "Pojišťovna" (di dalam E1)
E8. BusinessRole "Státní správa" (di dalam E1)
E9. BusinessRole "Třetí strana" (di dalam E1)
E10. BusinessObject "Servisní a provozní historie" (di dalam E1)
E11. BusinessObject "Provozní údaje" (di dalam E1)
E12. BusinessObject "Pravidelná prohlídka" (di dalam E1)
E13. AndJunction "Junction" (di dalam E1)
E14. BusinessObject "Garanční servisní úkon" (di dalam E1)
E15. Product "Evidence servisní a provozní historie" (di dalam E1)
E16. BusinessService "Evidence provozních údajů" (di dalam E15)
E17. BusinessService "Evidence pravidelných prohlídek" (di dalam E15)
E18. BusinessService "Evidence garančních servisních úkonů" (di dalam E15)
E19. BusinessService "Evidence nezáručních servisních úkonů" (di dalam E15)
E20. BusinessService "Evidence pojistných událostí" (di dalam E15)
E21. BusinessService "Evidence výrobní konfigurace auta" (di dalam E15)
E22. BusinessService "Evidence protokolů o krádeži auta" (di dalam E15)
E23. BusinessService "Evidence kontrol STK" (di dalam E15)
E24. BusinessObject "Nezáruční servisní úkon" (di dalam E1)
E25. BusinessObject "Výrobní konfigurace auta" (di dalam E1)
E26. BusinessFunction "Evidování servisní a provozní historie" (di dalam E1)
E27. BusinessFunction "Zapisování provozních údajů" (di dalam E26)
E28. BusinessFunction "Zapisování pravidelných prohlídek" (di dalam E26)
E29. BusinessFunction "Zapisování garančních servisních úkonů" (di dalam E26)
E30. BusinessFunction "Zapisování nezáručních servisních úkonů" (di dalam E26)
E31. BusinessFunction "Zapisování pojistných událostí" (di dalam E26)
E32. BusinessFunction "Zapisování výrobních konfigurací aut" (di dalam E26)
E33. BusinessFunction "Zapisování protokolů o krádežích aut" (di dalam E26)
E34. BusinessFunction "Zapisování kontroly STK" (di dalam E26)
E35. BusinessObject "Pojistná událost" (di dalam E1)
E36. BusinessObject "Protokol o krádeži auta" (di dalam E1)
E37. BusinessFunction "Prohlížení provozních údajů" (di dalam E26)
E38. BusinessFunction "Prohlížení pravidelných prohlídek" (di dalam E26)
E39. BusinessFunction "Prohlížení garančních servisních úkonů" (di dalam E26)
E40. BusinessFunction "Prohlížení nezáručních servisních úkonů" (di dalam E26)
E41. BusinessFunction "Prohlížení pojistných událostí" (di dalam E26)
E42. BusinessFunction "Prohlížení výrobních konfigurací aut" (di dalam E26)
E43. BusinessFunction "Prohlížení protokolů o krádežích aut" (di dalam E26)
E44. BusinessFunction "Prohlížení kontrol STK" (di dalam E26)
E45. BusinessObject "Kontrola STK" (di dalam E1)
E46. Container "Aplikační architektura"
E47. AndJunction "Junction" (di dalam E46)
E48. AndJunction "Junction" (di dalam E46)
E49. ApplicationService "Zapisování provozních záznamů" (di dalam E46)
E50. ApplicationService "Zapisování servisních záznamů" (di dalam E46)
E51. ApplicationService "Vyhledávání záznamů" (di dalam E46)
E52. ApplicationComponent "IoT klient" (di dalam E46)
E53. ApplicationComponent "Běžný klient" (di dalam E46)
E54. DataObject "Databáze záznamů" (di dalam E46)
E55. DataObject "Provozní záznam" (di dalam E46)
E56. ApplicationFunction "Zapsání provozního záznamu" (di dalam E52)
E57. ApplicationFunction "Zapsání servisního záznamu" (di dalam E53)
E58. ApplicationFunction "Vyhledání záznamu" (di dalam E53)
E59. DataObject "Servisní záznam" (di dalam E46)
E60. ApplicationInterface "API rozhraní" (di dalam E46)
E61. Container "Technologická architektura"
E62. TechnologyInterface "API rozhraní" (di dalam E61)
E63. Node "Uzel sítě" (di dalam E61)
E64. Artifact "Distribuovaný orientovaný acyklický graf" (di dalam E61)
E65. Artifact "Nepotvrzený list grafu" (di dalam E61)
E66. TechnologyProcess "Zapsání nového listu grafu" (di dalam E63)
E67. TechnologyProcess "Zapsání nového listu grafu s dokumentem" (di dalam E63)
E68. TechnologyProcess "Vyhledání existujícího uzlu grafu" (di dalam E63)
E69. Artifact "Potvrzený uzel grafu" (di dalam E61)
E70. Artifact "Dokument" (di dalam E61)
E71. Device "Automobil" (di dalam E61)
E72. Device "Počítač" (di dalam E61)
E73. CommunicationNetwork "IPFS úložiště" (di dalam E61)

Hubungan:
R1. Aggregation dari E10 ke E11
R2. Aggregation dari E10 ke E12
R3. Aggregation dari E10 ke E14
R4. Aggregation dari E10 ke E24
R5. Aggregation dari E10 ke E25
R6. Aggregation dari E10 ke E35
R7. Aggregation dari E10 ke E36
R8. Aggregation dari E10 ke E45
R9. Serving dari E23 ke E13
R10. Serving dari E16 ke E13
R11. Serving dari E21 ke E13
R12. Serving dari E19 ke E13
R13. Serving dari E18 ke E13
R14. Serving dari E17 ke E13
R15. Serving dari E22 ke E13
R16. Serving dari E20 ke E13
R17. Access dengan accessType=Write dari E26 ke E10
R18. Realization dari E28 ke E17
R19. Realization dari E29 ke E18
R20. Realization dari E30 ke E19
R21. Realization dari E31 ke E20
R22. Realization dari E32 ke E21
R23. Realization dari E33 ke E22
R24. Realization dari E34 ke E23
R25. Realization dari E37 ke E16
R26. Realization dari E38 ke E17
R27. Realization dari E39 ke E18
R28. Realization dari E27 ke E16
R29. Realization dari E40 ke E19
R30. Realization dari E41 ke E20
R31. Realization dari E42 ke E21
R32. Realization dari E43 ke E22
R33. Realization dari E44 ke E23
R34. Serving dari E13 ke E9
R35. Serving dari E13 ke E8
R36. Serving dari E13 ke E7
R37. Serving dari E13 ke E6
R38. Serving dari E13 ke E5
R39. Serving dari E13 ke E4
R40. Serving dari E13 ke E2
R41. Serving dari E13 ke E3
R42. Aggregation dari E54 ke E59
R43. Aggregation dari E54 ke E55
R44. Realization dari E54 ke E10
R45. Serving dari E49 ke E27
R46. Serving dari E50 ke E47
R47. Serving dari E51 ke E48
R48. Serving dari E48 ke E37
R49. Serving dari E48 ke E38
R50. Serving dari E48 ke E39
R51. Serving dari E48 ke E40
R52. Serving dari E48 ke E41
R53. Serving dari E48 ke E42
R54. Serving dari E48 ke E43
R55. Serving dari E48 ke E44
R56. Serving dari E47 ke E28
R57. Serving dari E47 ke E29
R58. Serving dari E47 ke E30
R59. Serving dari E47 ke E31
R60. Serving dari E47 ke E32
R61. Serving dari E47 ke E33
R62. Serving dari E47 ke E34
R63. Composition dari E52 ke E60
R64. Access dengan accessType=Write dari E52 ke E54
R65. Realization dari E56 ke E49
R66. Composition dari E53 ke E60
R67. Access dengan accessType=Write dari E53 ke E54
R68. Realization dari E57 ke E50
R69. Realization dari E58 ke E51
R70. Composition dari E69 ke E70
R71. Realization dari E62 ke E60
R72. Composition dari E63 ke E62
R73. Access dengan accessType=Write dari E63 ke E64
R74. Serving dari E71 ke E63
R75. Serving dari E72 ke E63
R76. Serving dari E73 ke E63
R77. Aggregation dari E64 ke E69
R78. Realization dari E64 ke E54
R79. Aggregation dari E64 ke E65
