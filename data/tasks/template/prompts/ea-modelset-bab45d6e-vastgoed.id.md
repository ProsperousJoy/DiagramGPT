Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 60 elemen dan 118 hubungan.
Judul: Vastgoed

Elemen:
E1. Grouping "Informatiedomeinmodel Vastgoed"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. DataObject "Overeenkomst" (di dalam E1)
E5. DataObject "Garantie" (di dalam E1)
E6. Label "Financiën" (di dalam E2)
E7. DataObject "Publicatie" (di dalam E1)
E8. Label "Projectontwikkeling" (di dalam E2)
E9. Label "Relaties" (di dalam E2)
E10. Label "Overeenkomsten" (di dalam E2)
E11. DataObject "Relatierol" (di dalam E1)
E12. Label "Vastgoed" (di dalam E2)
E13. Label "Dossier" (di dalam E2)
E14. DataObject "Prijscomponent" (di dalam E1)
E15. Label "Onderhoud" (di dalam E2)
E16. DataObject "Cluster" (di dalam E1)
E17. Label "Woonruimteverdeling" (di dalam E2)
E18. Label "Energie" (di dalam E2)
E19. DataObject "Conditiemeting" (di dalam E1)
E20. Label "Kwaliteit" (di dalam E2)
E21. DataObject "Relatie" (di dalam E1)
E22. DataObject "Ruimte" (di dalam E1)
E23. Label "Algemeen" (di dalam E2)
E24. DataObject "CollectiefObject" (di dalam E1)
E25. DataObject "BouwkundigElement" (di dalam E1)
E26. DataObject "WozEenheid" (di dalam E1)
E27. DataObject "KadasterPerceel" (di dalam E1)
E28. DataObject "Eenheid" (di dalam E1)
E29. DataObject "Taxatie" (di dalam E1)
E30. DataObject "Bouwdeel" (di dalam E1)
E31. DataObject "Gebouw" (di dalam E1)
E32. DataObject "Eenheidcriterium" (di dalam E1)
E33. DataObject "Energieprestatie" (di dalam E1)
E34. DataObject "Renovatie" (di dalam E1)
E35. DataObject "EenheidToestand" (di dalam E1)
E36. DataObject "Pand" (di dalam E1)
E37. DataObject "BagPand" (di dalam E1)
E38. DataObject "ZekerheidVerpanding" (di dalam E1)
E39. DataObject "BagAdres" (di dalam E1)
E40. DataObject "AdresseerbaarObjectBasisregistratie" (di dalam E1)
E41. DataObject "Marktwaarde" (di dalam E1)
E42. DataObject "Buurt" (di dalam E1)
E43. DataObject "WoningwaarderingResultaat" (di dalam E1)
E44. DataObject "Beleidswaarde" (di dalam E1)
E45. DataObject "Adres" (di dalam E1)
E46. DataObject "Wijk" (di dalam E1)
E47. DataObject "Afspraakverzoek" (di dalam E1)
E48. DataObject "WoningwaarderingGroep" (di dalam E1)
E49. DataObject "Woningwaardering" (di dalam E1)
E50. DataObject "Woonplaats" (di dalam E1)
E51. DataObject "BagWoonplaats" (di dalam E1)
E52. DataObject "BuitenlandsAdres" (di dalam E1)
E53. DataObject "Postadres" (di dalam E1)
E54. DataObject "Eenheidadres" (di dalam E1)
E55. DataObject "Gemeente" (di dalam E1)
E56. DataObject "Stadsdeel" (di dalam E1)
E57. DataObject "WoningwaarderingCriteriumGroep" (di dalam E1)
E58. DataObject "WoningwaarderingCriterium" (di dalam E1)
E59. DataObject "Geometrie" (di dalam E1)
E60. DataObject "Punt" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E24 ke E21 "relaties"
R2. Association dengan isDirected=true dari E24 ke E30 "bouwdelen"
R3. Association dengan isDirected=true dari E24 ke E28 "eenheden"
R4. Association dengan isDirected=true dari E24 ke E5 "garanties"
R5. Association dengan isDirected=true dari E24 ke E16 "clusters"
R6. Association dengan isDirected=true dari E24 ke E45 "adres"
R7. Association dengan isDirected=true dari E50 ke E55 "gemeente"
R8. Association dengan isDirected=true dari E50 ke E59 "geometrie"
R9. Association dengan isDirected=true dari E50 ke E46 "wijken"
R10. Association dengan isDirected=true dari E50 ke E51 "bag"
R11. Association dengan isDirected=true dari E45 ke E39 "bag"
R12. Association dengan isDirected=true dari E25 ke E30 "bouwdeel"
R13. Association dengan isDirected=true dari E25 ke E5 "garanties"
R14. Association dengan isDirected=true dari E25 ke E21 "relaties"
R15. Association dengan isDirected=true dari E38 ke E28 "eenheid"
R16. Association dengan isDirected=true dari E38 ke E21 "relaties"
R17. Specialization dari E52 ke E45
R18. Association dengan isDirected=true dari E39 ke E28 "eenheden"
R19. Association dengan isDirected=true dari E19 ke E16 "conditiemetingen"
R20. Association dengan isDirected=true dari E31 ke E30 "bouwdelen"
R21. Association dengan isDirected=true dari E31 ke E28 "eenheden"
R22. Association dengan isDirected=true dari E31 ke E42 "buurt"
R23. Association dengan isDirected=true dari E31 ke E46 "wijk"
R24. Association dengan isDirected=true dari E31 ke E36 "panden"
R25. Association dengan isDirected=true dari E31 ke E27 "percelen"
R26. Association dengan isDirected=true dari E16 ke E5 "garanties"
R27. Association dengan isDirected=true dari E16 ke E16 "bovenliggendCluster"
R28. Association dengan isDirected=true dari E16 ke E24 "collectieveObjecten"
R29. Association dengan isDirected=true dari E16 ke E28 "eenheden"
R30. Association dengan isDirected=true dari E16 ke E59 "geometrie"
R31. Association dengan isDirected=true dari E16 ke E21 "relaties"
R32. Association dengan isDirected=true dari E36 ke E40 "adresseerbaarObjectenBasisregistratie"
R33. Association dengan isDirected=true dari E36 ke E30 "bouwdelen"
R34. Association dengan isDirected=true dari E36 ke E28 "eenheden"
R35. Association dengan isDirected=true dari E36 ke E59 "geometrie"
R36. Association dengan isDirected=true dari E36 ke E37 "bag"
R37. Association dengan isDirected=true dari E36 ke E34 "renovatie"
R38. Association dengan isDirected=true dari E36 ke E31 "gebouw"
R39. Association dengan isDirected=true dari E49 ke E28 "eenheid"
R40. Association dengan isDirected=true dari E49 ke E48 "groep"
R41. Association dengan isDirected=true dari E49 ke E58 "criterium"
R42. Association dengan isDirected=true dari E58 ke E57 "criteriumGroep"
R43. Association dengan isDirected=true dari E48 ke E28 "eenheid"
R44. Association dengan isDirected=true dari E48 ke E57 "criteriumGroep"
R45. Association dengan isDirected=true dari E48 ke E49 "woningwaarderingen"
R46. Association dengan isDirected=true dari E46 ke E59 "geometrie"
R47. Association dengan isDirected=true dari E46 ke E56 "stadsdeel"
R48. Association dengan isDirected=true dari E46 ke E42 "buurten"
R49. Association dengan isDirected=true dari E46 ke E50 "woonplaats"
R50. Association dengan isDirected=true dari E35 ke E28 "eenheid"
R51. Association dengan isDirected=true dari E57 ke E58 "woningwaarderingCriteria"
R52. Association dengan isDirected=true dari E42 ke E59 "geometrie"
R53. Association dengan isDirected=true dari E42 ke E46 "wijk"
R54. Association dengan isDirected=true dari E42 ke E31 "gebouwen"
R55. Association dengan isDirected=true dari E5 ke E28 "eenheden"
R56. Association dengan isDirected=true dari E5 ke E24 "collectieveObjecten"
R57. Association dengan isDirected=true dari E5 ke E16 "clusters"
R58. Association dengan isDirected=true dari E5 ke E25 "bouwkundigeElementen"
R59. Association dengan isDirected=true dari E5 ke E21 "relatie"
R60. Association dengan isDirected=true dari E41 ke E28 "eenheid"
R61. Association dengan isDirected=true dari E56 ke E59 "geometrie"
R62. Association dengan isDirected=true dari E56 ke E46 "wijken"
R63. Specialization dari E53 ke E45
R64. Association dengan isDirected=true dari E53 ke E50 "woonplaats"
R65. Association dengan isDirected=true dari E26 ke E28 "eenheid"
R66. Specialization dari E60 ke E59
R67. Association dengan isDirected=true dari E44 ke E28 "eenheid"
R68. Association dengan isDirected=true dari E44 ke E41 "marktwaarde"
R69. Association dengan isDirected=true dari E28 ke E7 "publicatie"
R70. Association dengan isDirected=true dari E28 ke E33 "energieprestaties"
R71. Association dengan isDirected=true dari E28 ke E4 "overeenkomsten"
R72. Association dengan isDirected=true dari E28 ke E21 "relaties"
R73. Association dengan isDirected=true dari E28 ke E29 "taxaties"
R74. Association dengan isDirected=true dari E28 ke E32 "criteria"
R75. Association dengan isDirected=true dari E28 ke E40 "adresseerbaarObjectBasisregistratie"
R76. Association dengan isDirected=true dari E28 ke E43 "woningwaarderingResultaat"
R77. Association dengan isDirected=true dari E28 ke E30 "bouwdelen"
R78. Association dengan isDirected=true dari E28 ke E28 "bovenliggendeEenheid"
R79. Association dengan isDirected=true dari E28 ke E44 "beleidswaarden"
R80. Association dengan isDirected=true dari E28 ke E38 "zekerheidsverpandingen"
R81. Association dengan isDirected=true dari E28 ke E26 "wozEenheden"
R82. Association dengan isDirected=true dari E28 ke E24 "collectieveObjecten"
R83. Association dengan isDirected=true dari E28 ke E31 "gebouw"
R84. Association dengan isDirected=true dari E28 ke E36 "panden"
R85. Association dengan isDirected=true dari E28 ke E34 "renovatie"
R86. Association dengan isDirected=true dari E28 ke E35 "toestand"
R87. Association dengan isDirected=true dari E28 ke E45 "adres"
R88. Association dengan isDirected=true dari E28 ke E41 "marktwaarden"
R89. Association dengan isDirected=true dari E28 ke E47 "benodigdeAfspraakVerzoeken"
R90. Association dengan isDirected=true dari E28 ke E14 "prijscomponenten"
R91. Association dengan isDirected=true dari E28 ke E22 "ruimten"
R92. Association dengan isDirected=true dari E30 ke E30 "bouwdelen"
R93. Association dengan isDirected=true dari E30 ke E28 "eenheden"
R94. Association dengan isDirected=true dari E30 ke E36 "pand"
R95. Association dengan isDirected=true dari E30 ke E31 "gebouw"
R96. Association dengan isDirected=true dari E30 ke E25 "bouwkundigeElementen"
R97. Association dengan isDirected=true dari E30 ke E24 "collectieveObjecten"
R98. Association dengan isDirected=true dari E43 ke E48 "groepen"
R99. Association dengan isDirected=true dari E43 ke E28 "eenheid"
R100. Association dengan isDirected=true dari E40 ke E36 "bagPandenBasisregistratie"
R101. Association dengan isDirected=true dari E40 ke E45 "bagNevenadressen"
R102. Association dengan isDirected=true dari E40 ke E45 "hoofdadres"
R103. Association dengan isDirected=true dari E40 ke E59 "geometrie"
R104. Association dengan isDirected=true dari E55 ke E50 "woonplaatsen"
R105. Association dengan isDirected=true dari E55 ke E56 "stadsdelen"
R106. Association dengan isDirected=true dari E55 ke E59 "geometrie"
R107. Association dengan isDirected=true dari E29 ke E28 "eenheid"
R108. Association dengan isDirected=true dari E33 ke E28 "eenheid"
R109. Association dengan isDirected=true dari E33 ke E21 "relatie"
R110. Specialization dari E54 ke E45
R111. Association dengan isDirected=true dari E54 ke E50 "woonplaats"
R112. Association dengan isDirected=true dari E54 ke E55 "gemeente"
R113. Association dengan isDirected=true dari E54 ke E46 "wijk"
R114. Association dengan isDirected=true dari E54 ke E42 "buurt"
R115. Association dengan isDirected=true dari E54 ke E59 "geometrie"
R116. Association dengan isDirected=true dari E21 ke E11 "rollen"
R117. Association dengan isDirected=true dari E4 ke E5 "garanties"
R118. Association dengan isDirected=true dari E22 ke E28 "eenheid"
