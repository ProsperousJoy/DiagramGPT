Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 109 elemen dan 161 hubungan.
Judul: RSGB Model

Elemen:
E1. BusinessObject "Object"
E2. BusinessObject "Rapportagemoment"
E3. BusinessObject "Subsidie"
E4. BusinessObject "Schuldeiser"
E5. BusinessObject "Leverancier"
E6. BusinessObject "Huishouden"
E7. BusinessObject "Huurder"
E8. BusinessObject "Gezagsverhouding"
E9. BusinessObject "Eigenaar"
E10. BusinessObject "Inkomensvoorziening"
E11. BusinessObject "Pachter"
E12. BusinessObject "Fraudegegevens"
E13. BusinessObject "Leverancier"
E14. BusinessObject "Regeling"
E15. BusinessObject "Gemachtigde"
E16. BusinessObject "Client"
E17. BusinessObject "Bevoegd Gezag"
E18. BusinessObject "Ouder Of Verzorger"
E19. BusinessObject "LocatieaanduidingWozObject"
E20. BusinessObject "Asielstatushouder"
E21. BusinessObject "Initiatiefnemer"
E22. BusinessObject "Leerling"
E23. BusinessObject "Binnenlocatie"
E24. BusinessObject "Areaal"
E25. BusinessObject "Schuldhulptraject"
E26. Grouping "RSGB Model"
E27. BusinessObject "Nationaliteit" (di dalam E26)
E28. BusinessObject "IngeschrevenPersoon" (di dalam E26)
E29. BusinessObject "Huishouden" (di dalam E26)
E30. BusinessObject "Indiener"
E31. BusinessObject "Onbestemd Adres" (di dalam E26)
E32. BusinessObject "Buurt" (di dalam E26)
E33. BusinessObject "Wijk" (di dalam E26)
E34. BusinessObject "BenoemdTerrein" (di dalam E26)
E35. BusinessObject "Verblijfstitel" (di dalam E26)
E36. BusinessObject "Reisdocument" (di dalam E26)
E37. BusinessObject "OverigeAdresseerbaarObjectAanduiding" (di dalam E26)
E38. BusinessObject "OpenbareRuimte" (di dalam E26)
E39. BusinessObject "Woonplaats" (di dalam E26)
E40. BusinessObject "Gemeente" (di dalam E26)
E41. BusinessObject "WOZ-object" (di dalam E26)
E42. BusinessObject "Nummeraanduiding" (di dalam E26)
E43. BusinessObject "Briefadres" (di dalam E26)
E44. BusinessObject "Taak"
E45. BusinessObject "WOZ-deelobject" (di dalam E26)
E46. BusinessObject "Parkeervergunning"
E47. BusinessObject "Rechtspersoon" (di dalam E26)
E48. BusinessObject "BenoemdObject" (di dalam E26)
E49. BusinessObject "Appartementsrecht" (di dalam E26)
E50. BusinessObject "Tenaamstelling" (di dalam E26)
E51. BusinessObject "Zekerheidsrecht" (di dalam E26)
E52. BusinessObject "Ingezetene" (di dalam E26)
E53. BusinessObject "Vastgoed Contract"
E54. BusinessObject "ZakelijkRecht" (di dalam E26)
E55. BusinessObject "AanvraagOfMelding"
E56. BusinessObject "KadastraleOnroerendeZaakAantekening" (di dalam E26)
E57. BusinessObject "KadastraleOnroerendeZaak" (di dalam E26)
E58. BusinessObject "Pand" (di dalam E26)
E59. BusinessObject "AdresseerbaarObjectAanduiding" (di dalam E26)
E60. BusinessObject "Verblijfsobject" (di dalam E26)
E61. BusinessObject "GebouwdObject" (di dalam E26)
E62. BusinessObject "KadastraalPerceel" (di dalam E26)
E63. BusinessObject "Vestiging" (di dalam E26)
E64. BusinessObject "MaatschappelijkeActiviteit" (di dalam E26)
E65. BusinessObject "NatuurlijkPersoon" (di dalam E26)
E66. BusinessObject "NietNatuurlijkPersoon" (di dalam E26)
E67. BusinessObject "Appartementsrechtsplitsing" (di dalam E26)
E68. BusinessObject "Grondbeheerder"
E69. BusinessObject "Schuldhulporganisatie"
E70. BusinessObject "Werkgelegenheid"
E71. BusinessObject "Sociale Groep"
E72. BusinessObject "Raadslid"
E73. BusinessObject "Gebruiksdoel"
E74. BusinessObject "KadastraleMutatie"
E75. BusinessObject "Vastgoedobject"
E76. BusinessObject "Zakelijk Recht"
E77. BusinessObject "CultuurOnbebouwd"
E78. BusinessObject "Museumrelatie"
E79. BusinessObject "School"
E80. BusinessObject "Hotel"
E81. BusinessObject "Vreemdeling"
E82. BusinessObject "Collegelid"
E83. BusinessObject "Beschermde Status"
E84. BusinessObject "Belanghebbende"
E85. BusinessObject "Sportvereniging"
E86. BusinessObject "Verkooppunt"
E87. BusinessObject "Partner"
E88. BusinessObject "Geo-Object"
E89. BusinessObject "Lener"
E90. BusinessObject "Onderwijsinstituut"
E91. BusinessObject "Aanwezige Deelnemer"
E92. BusinessObject "Historisch Persoon"
E93. BusinessObject "Indiener"
E94. BusinessObject "Projectontwikkelaar"
E95. BusinessObject "Sociale Relatie"
E96. BusinessObject "Relatie"
E97. BusinessObject "Debiteur"
E98. BusinessObject "Kandidaat"
E99. BusinessObject "Sollicitant"
E100. BusinessObject "Rechthebbende"
E101. BusinessObject "Gemeentebegrafenis"
E102. BusinessObject "Relatie"
E103. BusinessObject "Uitgever"
E104. BusinessObject "Melding"
E105. BusinessObject "Projectleider"
E106. BusinessObject "Betrokkene"
E107. BusinessObject "Zorgmelding"
E108. BusinessObject "Bezoeker"
E109. BusinessObject "Informering"

Hubungan:
R1. Association dengan isDirected=true dari E33 ke E40 "ligt in"
R2. Association dengan isDirected=true dari E40 ke E40 "is overgegaan in"
R3. Association dengan isDirected=true dari E32 ke E33 "ligt in"
R4. Association dengan isDirected=true dari E41 ke E57 "bevat"
R5. Association dengan isDirected=true dari E41 ke E38 "ligt aan"
R6. Association dengan isDirected=true dari E57 ke E57 "gerelateerd"
R7. Association dengan isDirected=true dari E57 ke E57 "is ontstaan uit andere kadastrale onroerende zaak bij"
R8. Specialization dari E57 ke E1
R9. Association dengan isDirected=true dari E57 ke E77 "heeft"
R10. Association dengan isDirected=true dari E38 ke E39 "ligt in"
R11. Association dengan isDirected=true dari E45 ke E58 "bestaat uit"
R12. Association dengan isDirected=true dari E45 ke E48 "bestaat uit"
R13. Association dengan isDirected=true dari E45 ke E41 "is onderdeel van"
R14. Association dengan isDirected=true dari E39 ke E40 "ligt in"
R15. Association dengan isDirected=true dari E60 ke E58 "maakt deel uit van"
R16. Specialization dari E60 ke E59 "is specialisatie van"
R17. Association dengan isDirected=true dari E60 ke E75 "heeft"
R18. Specialization dari E60 ke E61 "is specialisatie van"
R19. Association dengan isDirected=true dari E58 ke E32 "zonder verblijfsobject ligt in"
R20. Specialization dari E58 ke E88
R21. Association dengan isDirected=true dari E58 ke E75 "heeft"
R22. Specialization dari E61 ke E48 "is specialisatie van"
R23. Association dengan isDirected=true dari E61 ke E73 "heeft"
R24. Specialization dari E49 ke E57 "is specialisatie van"
R25. Association dengan isDirected=true dari E28 ke E28 "Ouder 1"
R26. Association dengan isDirected=true dari E28 ke E10 "heeft uitkering"
R27. Association dengan isDirected=true dari E28 ke E8 "gezaghebbende"
R28. Specialization dari E28 ke E65 "is specialisatie van"
R29. Association dengan isDirected=true dari E28 ke E28 "Ouder 2"
R30. Association dengan isDirected=true dari E28 ke E12 "heeft financiele situatie"
R31. Association dengan isDirected=true dari E28 ke E42 "heeft als adres"
R32. Association dengan isDirected=true dari E28 ke E14
R33. Association dengan isDirected=true dari E28 ke E43
R34. Association dengan isDirected=true dari E28 ke E36 "is verstrekt aan"
R35. Specialization dari E42 ke E1
R36. Association dengan isDirected=true dari E42 ke E59 "heeft als hoofdadres"
R37. Association dengan isDirected=true dari E42 ke E32 "ligt in"
R38. Association dengan isDirected=true dari E42 ke E19 "verwijst naar"
R39. Association dengan isDirected=true dari E42 ke E39 "ligt in"
R40. Association dengan isDirected=true dari E42 ke E38 "ligt aan"
R41. Association dengan isDirected=true dari E42 ke E59 "heeft als nevenadres"
R42. Association dengan isDirected=true dari E43 ke E42
R43. Specialization dari E65 ke E47 "is specialisatie van"
R44. Association dengan isDirected=true dari E65 ke E6 "maakt onderdeel uit van"
R45. Association dengan isDirected=true dari E65 ke E71 "maakt deel uit van"
R46. Association dengan isDirected=true dari E65 ke E27 "heeft"
R47. Association dengan isDirected=true dari E29 ke E28 "heeft"
R48. Association dengan isDirected=true dari E52 ke E35 "heeft"
R49. Specialization dari E52 ke E28 "is specialisatie van"
R50. Association dengan isDirected=true dari E54 ke E54 "is belast met"
R51. Association dengan isDirected=true dari E54 ke E57 "rust op"
R52. Association dengan isDirected=true dari E54 ke E50 "is beperkt tot"
R53. Association dengan isDirected=true dari E50 ke E54 "heeft betrekking op"
R54. Association dengan isDirected=true dari E51 ke E57 "rust op"
R55. Association dengan isDirected=true dari E51 ke E50 "bezwaart"
R56. Association dengan isDirected=true dari E47 ke E2 "projectleider"
R57. Association dengan isDirected=true dari E47 ke E74 "betrokkenen"
R58. Association dengan isDirected=true dari E47 ke E50 "heeft"
R59. Association dengan isDirected=true dari E47 ke E3 "aanvrager"
R60. Association dengan isDirected=true dari E48 ke E48 "is ontstaan uit / overgegaan in"
R61. Specialization dari E48 ke E1
R62. Association dengan isDirected=true dari E64 ke E65 "is functionaris van"
R63. Association dengan isDirected=true dari E64 ke E47 "heeft als eigenaar"
R64. Association dengan isDirected=true dari E66 ke E8 "gezaghebbende"
R65. Association dengan isDirected=true dari E66 ke E63 "heeft"
R66. Specialization dari E66 ke E47 "is specialisatie van"
R67. Association dengan isDirected=true dari E66 ke E65 "contactpersoon"
R68. Specialization dari E62 ke E57 "is specialisatie van"
R69. Association dengan isDirected=true dari E56 ke E57 "heeft betrekking op"
R70. Association dengan isDirected=true dari E63 ke E48 "heeft hoofdlocatie in of op"
R71. Association dengan isDirected=true dari E63 ke E42 "heeft als locatie-adres"
R72. Association dengan isDirected=true dari E63 ke E70 "heeft"
R73. Association dengan isDirected=true dari E63 ke E64 "is hoofdvestiging van"
R74. Association dengan isDirected=true dari E63 ke E64 "betreft uitoefening van activiteiten door"
R75. Association dengan isDirected=true dari E63 ke E48 "heeft nevenlocatie in of op"
R76. Specialization dari E34 ke E48 "is specialisatie van"
R77. Specialization dari E31 ke E1
R78. Specialization dari E37 ke E42 "is specialisatie van"
R79. Association dengan isDirected=true dari E23 ke E60 "is gevestigd in"
R80. Association dengan isDirected=true dari E23 ke E33 "bedient"
R81. Association dengan isDirected=true dari E24 ke E33 "valt binnen"
R82. Association dengan isDirected=true dari E24 ke E32 "ligt in"
R83. Association dengan isDirected=true dari E19 ke E41 "heeft"
R84. Association dengan isDirected=true dari E20 ke E40 "is gekoppeld aan"
R85. Association dengan isDirected=true dari E25 ke E40 "onder verantwoordelijkheid van"
R86. Association dengan isDirected=true dari E75 ke E62 "betreft"
R87. Association dengan isDirected=true dari E75 ke E57 "betreft"
R88. Association dengan isDirected=true dari E75 ke E58 "betreft"
R89. Association dengan isDirected=true dari E8 ke E28 "betreft"
R90. Specialization dari E16 ke E28
R91. Specialization dari E18 ke E28
R92. Specialization dari E22 ke E28
R93. Specialization dari E76 ke E54
R94. Association dengan isDirected=true dari E74 ke E57 "betreft"
R95. Association dengan isDirected=true dari E74 ke E54 "heeft betrekking op"
R96. Association dengan isDirected=true dari E3 ke E47 "verstrekker"
R97. Specialization dari E4 ke E47
R98. Association dengan isDirected=true dari E30 ke E47 "is"
R99. Association dengan isDirected=true dari E46 ke E52
R100. Association dengan isDirected=true dari E46 ke E47 "houder"
R101. Association dengan isDirected=true dari E44 ke E47 "projectleider"
R102. Specialization dari E5 ke E47
R103. Specialization dari E7 ke E47
R104. Specialization dari E9 ke E47
R105. Association dengan isDirected=true dari E53 ke E47 "heeft"
R106. Specialization dari E11 ke E47
R107. Specialization dari E13 ke E47
R108. Specialization dari E15 ke E47
R109. Specialization dari E17 ke E47
R110. Specialization dari E21 ke E47
R111. Association dengan isDirected=true dari E106 ke E66 "is"
R112. Specialization dari E106 ke E47
R113. Association dengan isDirected=true dari E106 ke E65 "is"
R114. Specialization dari E68 ke E47
R115. Specialization dari E78 ke E47
R116. Specialization dari E84 ke E47
R117. Specialization dari E89 ke E47
R118. Specialization dari E93 ke E47
R119. Association dengan isDirected=true dari E55 ke E47 "melder"
R120. Specialization dari E97 ke E47
R121. Specialization dari E100 ke E47
R122. Specialization dari E103 ke E47
R123. Association dengan isDirected=true dari E1 ke E32 "is"
R124. Association dengan isDirected=true dari E1 ke E38 "is"
R125. Association dengan isDirected=true dari E1 ke E29 "is"
R126. Association dengan isDirected=true dari E1 ke E64 "is"
R127. Association dengan isDirected=true dari E1 ke E57 "is"
R128. Association dengan isDirected=true dari E1 ke E58 "is"
R129. Association dengan isDirected=true dari E1 ke E62 "is"
R130. Association dengan isDirected=true dari E1 ke E65 "is"
R131. Association dengan isDirected=true dari E1 ke E52 "Is"
R132. Association dengan isDirected=true dari E1 ke E66 "is"
R133. Association dengan isDirected=true dari E83 ke E38 "betreft"
R134. Association dengan isDirected=true dari E83 ke E58 "betreft"
R135. Association dengan isDirected=true dari E83 ke E57 "betreft"
R136. Specialization dari E80 ke E63
R137. Specialization dari E86 ke E63
R138. Specialization dari E69 ke E66
R139. Specialization dari E79 ke E66
R140. Specialization dari E85 ke E66
R141. Specialization dari E90 ke E66
R142. Specialization dari E94 ke E66
R143. Association dengan isDirected=true dari E6 ke E42 "heeft als adres"
R144. Specialization dari E81 ke E65
R145. Specialization dari E87 ke E65 "is een"
R146. Association dengan isDirected=true dari E91 ke E65 "is"
R147. Specialization dari E92 ke E65
R148. Association dengan isDirected=true dari E95 ke E65 "heeft"
R149. Specialization dari E96 ke E65
R150. Association dengan isDirected=true dari E98 ke E65 "betreft"
R151. Association dengan isDirected=true dari E101 ke E65 "heeft"
R152. Specialization dari E99 ke E65
R153. Specialization dari E102 ke E65
R154. Association dengan isDirected=true dari E104 ke E65 "melder"
R155. Specialization dari E105 ke E65
R156. Association dengan isDirected=true dari E107 ke E65 "betreft"
R157. Association dengan isDirected=true dari E107 ke E65 "betrokkenen"
R158. Association dengan isDirected=true dari E109 ke E65 "informering"
R159. Specialization dari E108 ke E65
R160. Specialization dari E72 ke E52
R161. Specialization dari E82 ke E52
