Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 60 elements and 118 relationships.
Title: Vastgoed

Elements:
E1. Grouping "Informatiedomeinmodel Vastgoed"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. DataObject "Overeenkomst" (inside E1)
E5. DataObject "Garantie" (inside E1)
E6. Label "Financiën" (inside E2)
E7. DataObject "Publicatie" (inside E1)
E8. Label "Projectontwikkeling" (inside E2)
E9. Label "Relaties" (inside E2)
E10. Label "Overeenkomsten" (inside E2)
E11. DataObject "Relatierol" (inside E1)
E12. Label "Vastgoed" (inside E2)
E13. Label "Dossier" (inside E2)
E14. DataObject "Prijscomponent" (inside E1)
E15. Label "Onderhoud" (inside E2)
E16. DataObject "Cluster" (inside E1)
E17. Label "Woonruimteverdeling" (inside E2)
E18. Label "Energie" (inside E2)
E19. DataObject "Conditiemeting" (inside E1)
E20. Label "Kwaliteit" (inside E2)
E21. DataObject "Relatie" (inside E1)
E22. DataObject "Ruimte" (inside E1)
E23. Label "Algemeen" (inside E2)
E24. DataObject "CollectiefObject" (inside E1)
E25. DataObject "BouwkundigElement" (inside E1)
E26. DataObject "WozEenheid" (inside E1)
E27. DataObject "KadasterPerceel" (inside E1)
E28. DataObject "Eenheid" (inside E1)
E29. DataObject "Taxatie" (inside E1)
E30. DataObject "Bouwdeel" (inside E1)
E31. DataObject "Gebouw" (inside E1)
E32. DataObject "Eenheidcriterium" (inside E1)
E33. DataObject "Energieprestatie" (inside E1)
E34. DataObject "Renovatie" (inside E1)
E35. DataObject "EenheidToestand" (inside E1)
E36. DataObject "Pand" (inside E1)
E37. DataObject "BagPand" (inside E1)
E38. DataObject "ZekerheidVerpanding" (inside E1)
E39. DataObject "BagAdres" (inside E1)
E40. DataObject "AdresseerbaarObjectBasisregistratie" (inside E1)
E41. DataObject "Marktwaarde" (inside E1)
E42. DataObject "Buurt" (inside E1)
E43. DataObject "WoningwaarderingResultaat" (inside E1)
E44. DataObject "Beleidswaarde" (inside E1)
E45. DataObject "Adres" (inside E1)
E46. DataObject "Wijk" (inside E1)
E47. DataObject "Afspraakverzoek" (inside E1)
E48. DataObject "WoningwaarderingGroep" (inside E1)
E49. DataObject "Woningwaardering" (inside E1)
E50. DataObject "Woonplaats" (inside E1)
E51. DataObject "BagWoonplaats" (inside E1)
E52. DataObject "BuitenlandsAdres" (inside E1)
E53. DataObject "Postadres" (inside E1)
E54. DataObject "Eenheidadres" (inside E1)
E55. DataObject "Gemeente" (inside E1)
E56. DataObject "Stadsdeel" (inside E1)
E57. DataObject "WoningwaarderingCriteriumGroep" (inside E1)
E58. DataObject "WoningwaarderingCriterium" (inside E1)
E59. DataObject "Geometrie" (inside E1)
E60. DataObject "Punt" (inside E1)

Relationships:
R1. Association with isDirected=true from E24 to E21 "relaties"
R2. Association with isDirected=true from E24 to E30 "bouwdelen"
R3. Association with isDirected=true from E24 to E28 "eenheden"
R4. Association with isDirected=true from E24 to E5 "garanties"
R5. Association with isDirected=true from E24 to E16 "clusters"
R6. Association with isDirected=true from E24 to E45 "adres"
R7. Association with isDirected=true from E50 to E55 "gemeente"
R8. Association with isDirected=true from E50 to E59 "geometrie"
R9. Association with isDirected=true from E50 to E46 "wijken"
R10. Association with isDirected=true from E50 to E51 "bag"
R11. Association with isDirected=true from E45 to E39 "bag"
R12. Association with isDirected=true from E25 to E30 "bouwdeel"
R13. Association with isDirected=true from E25 to E5 "garanties"
R14. Association with isDirected=true from E25 to E21 "relaties"
R15. Association with isDirected=true from E38 to E28 "eenheid"
R16. Association with isDirected=true from E38 to E21 "relaties"
R17. Specialization from E52 to E45
R18. Association with isDirected=true from E39 to E28 "eenheden"
R19. Association with isDirected=true from E19 to E16 "conditiemetingen"
R20. Association with isDirected=true from E31 to E30 "bouwdelen"
R21. Association with isDirected=true from E31 to E28 "eenheden"
R22. Association with isDirected=true from E31 to E42 "buurt"
R23. Association with isDirected=true from E31 to E46 "wijk"
R24. Association with isDirected=true from E31 to E36 "panden"
R25. Association with isDirected=true from E31 to E27 "percelen"
R26. Association with isDirected=true from E16 to E5 "garanties"
R27. Association with isDirected=true from E16 to E16 "bovenliggendCluster"
R28. Association with isDirected=true from E16 to E24 "collectieveObjecten"
R29. Association with isDirected=true from E16 to E28 "eenheden"
R30. Association with isDirected=true from E16 to E59 "geometrie"
R31. Association with isDirected=true from E16 to E21 "relaties"
R32. Association with isDirected=true from E36 to E40 "adresseerbaarObjectenBasisregistratie"
R33. Association with isDirected=true from E36 to E30 "bouwdelen"
R34. Association with isDirected=true from E36 to E28 "eenheden"
R35. Association with isDirected=true from E36 to E59 "geometrie"
R36. Association with isDirected=true from E36 to E37 "bag"
R37. Association with isDirected=true from E36 to E34 "renovatie"
R38. Association with isDirected=true from E36 to E31 "gebouw"
R39. Association with isDirected=true from E49 to E28 "eenheid"
R40. Association with isDirected=true from E49 to E48 "groep"
R41. Association with isDirected=true from E49 to E58 "criterium"
R42. Association with isDirected=true from E58 to E57 "criteriumGroep"
R43. Association with isDirected=true from E48 to E28 "eenheid"
R44. Association with isDirected=true from E48 to E57 "criteriumGroep"
R45. Association with isDirected=true from E48 to E49 "woningwaarderingen"
R46. Association with isDirected=true from E46 to E59 "geometrie"
R47. Association with isDirected=true from E46 to E56 "stadsdeel"
R48. Association with isDirected=true from E46 to E42 "buurten"
R49. Association with isDirected=true from E46 to E50 "woonplaats"
R50. Association with isDirected=true from E35 to E28 "eenheid"
R51. Association with isDirected=true from E57 to E58 "woningwaarderingCriteria"
R52. Association with isDirected=true from E42 to E59 "geometrie"
R53. Association with isDirected=true from E42 to E46 "wijk"
R54. Association with isDirected=true from E42 to E31 "gebouwen"
R55. Association with isDirected=true from E5 to E28 "eenheden"
R56. Association with isDirected=true from E5 to E24 "collectieveObjecten"
R57. Association with isDirected=true from E5 to E16 "clusters"
R58. Association with isDirected=true from E5 to E25 "bouwkundigeElementen"
R59. Association with isDirected=true from E5 to E21 "relatie"
R60. Association with isDirected=true from E41 to E28 "eenheid"
R61. Association with isDirected=true from E56 to E59 "geometrie"
R62. Association with isDirected=true from E56 to E46 "wijken"
R63. Specialization from E53 to E45
R64. Association with isDirected=true from E53 to E50 "woonplaats"
R65. Association with isDirected=true from E26 to E28 "eenheid"
R66. Specialization from E60 to E59
R67. Association with isDirected=true from E44 to E28 "eenheid"
R68. Association with isDirected=true from E44 to E41 "marktwaarde"
R69. Association with isDirected=true from E28 to E7 "publicatie"
R70. Association with isDirected=true from E28 to E33 "energieprestaties"
R71. Association with isDirected=true from E28 to E4 "overeenkomsten"
R72. Association with isDirected=true from E28 to E21 "relaties"
R73. Association with isDirected=true from E28 to E29 "taxaties"
R74. Association with isDirected=true from E28 to E32 "criteria"
R75. Association with isDirected=true from E28 to E40 "adresseerbaarObjectBasisregistratie"
R76. Association with isDirected=true from E28 to E43 "woningwaarderingResultaat"
R77. Association with isDirected=true from E28 to E30 "bouwdelen"
R78. Association with isDirected=true from E28 to E28 "bovenliggendeEenheid"
R79. Association with isDirected=true from E28 to E44 "beleidswaarden"
R80. Association with isDirected=true from E28 to E38 "zekerheidsverpandingen"
R81. Association with isDirected=true from E28 to E26 "wozEenheden"
R82. Association with isDirected=true from E28 to E24 "collectieveObjecten"
R83. Association with isDirected=true from E28 to E31 "gebouw"
R84. Association with isDirected=true from E28 to E36 "panden"
R85. Association with isDirected=true from E28 to E34 "renovatie"
R86. Association with isDirected=true from E28 to E35 "toestand"
R87. Association with isDirected=true from E28 to E45 "adres"
R88. Association with isDirected=true from E28 to E41 "marktwaarden"
R89. Association with isDirected=true from E28 to E47 "benodigdeAfspraakVerzoeken"
R90. Association with isDirected=true from E28 to E14 "prijscomponenten"
R91. Association with isDirected=true from E28 to E22 "ruimten"
R92. Association with isDirected=true from E30 to E30 "bouwdelen"
R93. Association with isDirected=true from E30 to E28 "eenheden"
R94. Association with isDirected=true from E30 to E36 "pand"
R95. Association with isDirected=true from E30 to E31 "gebouw"
R96. Association with isDirected=true from E30 to E25 "bouwkundigeElementen"
R97. Association with isDirected=true from E30 to E24 "collectieveObjecten"
R98. Association with isDirected=true from E43 to E48 "groepen"
R99. Association with isDirected=true from E43 to E28 "eenheid"
R100. Association with isDirected=true from E40 to E36 "bagPandenBasisregistratie"
R101. Association with isDirected=true from E40 to E45 "bagNevenadressen"
R102. Association with isDirected=true from E40 to E45 "hoofdadres"
R103. Association with isDirected=true from E40 to E59 "geometrie"
R104. Association with isDirected=true from E55 to E50 "woonplaatsen"
R105. Association with isDirected=true from E55 to E56 "stadsdelen"
R106. Association with isDirected=true from E55 to E59 "geometrie"
R107. Association with isDirected=true from E29 to E28 "eenheid"
R108. Association with isDirected=true from E33 to E28 "eenheid"
R109. Association with isDirected=true from E33 to E21 "relatie"
R110. Specialization from E54 to E45
R111. Association with isDirected=true from E54 to E50 "woonplaats"
R112. Association with isDirected=true from E54 to E55 "gemeente"
R113. Association with isDirected=true from E54 to E46 "wijk"
R114. Association with isDirected=true from E54 to E42 "buurt"
R115. Association with isDirected=true from E54 to E59 "geometrie"
R116. Association with isDirected=true from E21 to E11 "rollen"
R117. Association with isDirected=true from E4 to E5 "garanties"
R118. Association with isDirected=true from E22 to E28 "eenheid"
