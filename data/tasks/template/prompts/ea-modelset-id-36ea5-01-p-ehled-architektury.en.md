Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 73 elements and 79 relationships.
Title: 01. Přehled architektury

Elements:
E1. Container "Business architektura"
E2. BusinessRole "Automobil" (inside E1)
E3. BusinessRole "Řidič" (inside E1)
E4. BusinessRole "Vlastník" (inside E1)
E5. BusinessRole "Autoservis" (inside E1)
E6. BusinessRole "Automobilka" (inside E1)
E7. BusinessRole "Pojišťovna" (inside E1)
E8. BusinessRole "Státní správa" (inside E1)
E9. BusinessRole "Třetí strana" (inside E1)
E10. BusinessObject "Servisní a provozní historie" (inside E1)
E11. BusinessObject "Provozní údaje" (inside E1)
E12. BusinessObject "Pravidelná prohlídka" (inside E1)
E13. AndJunction "Junction" (inside E1)
E14. BusinessObject "Garanční servisní úkon" (inside E1)
E15. Product "Evidence servisní a provozní historie" (inside E1)
E16. BusinessService "Evidence provozních údajů" (inside E15)
E17. BusinessService "Evidence pravidelných prohlídek" (inside E15)
E18. BusinessService "Evidence garančních servisních úkonů" (inside E15)
E19. BusinessService "Evidence nezáručních servisních úkonů" (inside E15)
E20. BusinessService "Evidence pojistných událostí" (inside E15)
E21. BusinessService "Evidence výrobní konfigurace auta" (inside E15)
E22. BusinessService "Evidence protokolů o krádeži auta" (inside E15)
E23. BusinessService "Evidence kontrol STK" (inside E15)
E24. BusinessObject "Nezáruční servisní úkon" (inside E1)
E25. BusinessObject "Výrobní konfigurace auta" (inside E1)
E26. BusinessFunction "Evidování servisní a provozní historie" (inside E1)
E27. BusinessFunction "Zapisování provozních údajů" (inside E26)
E28. BusinessFunction "Zapisování pravidelných prohlídek" (inside E26)
E29. BusinessFunction "Zapisování garančních servisních úkonů" (inside E26)
E30. BusinessFunction "Zapisování nezáručních servisních úkonů" (inside E26)
E31. BusinessFunction "Zapisování pojistných událostí" (inside E26)
E32. BusinessFunction "Zapisování výrobních konfigurací aut" (inside E26)
E33. BusinessFunction "Zapisování protokolů o krádežích aut" (inside E26)
E34. BusinessFunction "Zapisování kontroly STK" (inside E26)
E35. BusinessObject "Pojistná událost" (inside E1)
E36. BusinessObject "Protokol o krádeži auta" (inside E1)
E37. BusinessFunction "Prohlížení provozních údajů" (inside E26)
E38. BusinessFunction "Prohlížení pravidelných prohlídek" (inside E26)
E39. BusinessFunction "Prohlížení garančních servisních úkonů" (inside E26)
E40. BusinessFunction "Prohlížení nezáručních servisních úkonů" (inside E26)
E41. BusinessFunction "Prohlížení pojistných událostí" (inside E26)
E42. BusinessFunction "Prohlížení výrobních konfigurací aut" (inside E26)
E43. BusinessFunction "Prohlížení protokolů o krádežích aut" (inside E26)
E44. BusinessFunction "Prohlížení kontrol STK" (inside E26)
E45. BusinessObject "Kontrola STK" (inside E1)
E46. Container "Aplikační architektura"
E47. AndJunction "Junction" (inside E46)
E48. AndJunction "Junction" (inside E46)
E49. ApplicationService "Zapisování provozních záznamů" (inside E46)
E50. ApplicationService "Zapisování servisních záznamů" (inside E46)
E51. ApplicationService "Vyhledávání záznamů" (inside E46)
E52. ApplicationComponent "IoT klient" (inside E46)
E53. ApplicationComponent "Běžný klient" (inside E46)
E54. DataObject "Databáze záznamů" (inside E46)
E55. DataObject "Provozní záznam" (inside E46)
E56. ApplicationFunction "Zapsání provozního záznamu" (inside E52)
E57. ApplicationFunction "Zapsání servisního záznamu" (inside E53)
E58. ApplicationFunction "Vyhledání záznamu" (inside E53)
E59. DataObject "Servisní záznam" (inside E46)
E60. ApplicationInterface "API rozhraní" (inside E46)
E61. Container "Technologická architektura"
E62. TechnologyInterface "API rozhraní" (inside E61)
E63. Node "Uzel sítě" (inside E61)
E64. Artifact "Distribuovaný orientovaný acyklický graf" (inside E61)
E65. Artifact "Nepotvrzený list grafu" (inside E61)
E66. TechnologyProcess "Zapsání nového listu grafu" (inside E63)
E67. TechnologyProcess "Zapsání nového listu grafu s dokumentem" (inside E63)
E68. TechnologyProcess "Vyhledání existujícího uzlu grafu" (inside E63)
E69. Artifact "Potvrzený uzel grafu" (inside E61)
E70. Artifact "Dokument" (inside E61)
E71. Device "Automobil" (inside E61)
E72. Device "Počítač" (inside E61)
E73. CommunicationNetwork "IPFS úložiště" (inside E61)

Relationships:
R1. Aggregation from E10 to E11
R2. Aggregation from E10 to E12
R3. Aggregation from E10 to E14
R4. Aggregation from E10 to E24
R5. Aggregation from E10 to E25
R6. Aggregation from E10 to E35
R7. Aggregation from E10 to E36
R8. Aggregation from E10 to E45
R9. Serving from E23 to E13
R10. Serving from E16 to E13
R11. Serving from E21 to E13
R12. Serving from E19 to E13
R13. Serving from E18 to E13
R14. Serving from E17 to E13
R15. Serving from E22 to E13
R16. Serving from E20 to E13
R17. Access with accessType=Write from E26 to E10
R18. Realization from E28 to E17
R19. Realization from E29 to E18
R20. Realization from E30 to E19
R21. Realization from E31 to E20
R22. Realization from E32 to E21
R23. Realization from E33 to E22
R24. Realization from E34 to E23
R25. Realization from E37 to E16
R26. Realization from E38 to E17
R27. Realization from E39 to E18
R28. Realization from E27 to E16
R29. Realization from E40 to E19
R30. Realization from E41 to E20
R31. Realization from E42 to E21
R32. Realization from E43 to E22
R33. Realization from E44 to E23
R34. Serving from E13 to E9
R35. Serving from E13 to E8
R36. Serving from E13 to E7
R37. Serving from E13 to E6
R38. Serving from E13 to E5
R39. Serving from E13 to E4
R40. Serving from E13 to E2
R41. Serving from E13 to E3
R42. Aggregation from E54 to E59
R43. Aggregation from E54 to E55
R44. Realization from E54 to E10
R45. Serving from E49 to E27
R46. Serving from E50 to E47
R47. Serving from E51 to E48
R48. Serving from E48 to E37
R49. Serving from E48 to E38
R50. Serving from E48 to E39
R51. Serving from E48 to E40
R52. Serving from E48 to E41
R53. Serving from E48 to E42
R54. Serving from E48 to E43
R55. Serving from E48 to E44
R56. Serving from E47 to E28
R57. Serving from E47 to E29
R58. Serving from E47 to E30
R59. Serving from E47 to E31
R60. Serving from E47 to E32
R61. Serving from E47 to E33
R62. Serving from E47 to E34
R63. Composition from E52 to E60
R64. Access with accessType=Write from E52 to E54
R65. Realization from E56 to E49
R66. Composition from E53 to E60
R67. Access with accessType=Write from E53 to E54
R68. Realization from E57 to E50
R69. Realization from E58 to E51
R70. Composition from E69 to E70
R71. Realization from E62 to E60
R72. Composition from E63 to E62
R73. Access with accessType=Write from E63 to E64
R74. Serving from E71 to E63
R75. Serving from E72 to E63
R76. Serving from E73 to E63
R77. Aggregation from E64 to E69
R78. Realization from E64 to E54
R79. Aggregation from E64 to E65
