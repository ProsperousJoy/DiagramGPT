Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 109 elements and 161 relationships.
Title: RSGB Model

Elements:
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
E27. BusinessObject "Nationaliteit" (inside E26)
E28. BusinessObject "IngeschrevenPersoon" (inside E26)
E29. BusinessObject "Huishouden" (inside E26)
E30. BusinessObject "Indiener"
E31. BusinessObject "Onbestemd Adres" (inside E26)
E32. BusinessObject "Buurt" (inside E26)
E33. BusinessObject "Wijk" (inside E26)
E34. BusinessObject "BenoemdTerrein" (inside E26)
E35. BusinessObject "Verblijfstitel" (inside E26)
E36. BusinessObject "Reisdocument" (inside E26)
E37. BusinessObject "OverigeAdresseerbaarObjectAanduiding" (inside E26)
E38. BusinessObject "OpenbareRuimte" (inside E26)
E39. BusinessObject "Woonplaats" (inside E26)
E40. BusinessObject "Gemeente" (inside E26)
E41. BusinessObject "WOZ-object" (inside E26)
E42. BusinessObject "Nummeraanduiding" (inside E26)
E43. BusinessObject "Briefadres" (inside E26)
E44. BusinessObject "Taak"
E45. BusinessObject "WOZ-deelobject" (inside E26)
E46. BusinessObject "Parkeervergunning"
E47. BusinessObject "Rechtspersoon" (inside E26)
E48. BusinessObject "BenoemdObject" (inside E26)
E49. BusinessObject "Appartementsrecht" (inside E26)
E50. BusinessObject "Tenaamstelling" (inside E26)
E51. BusinessObject "Zekerheidsrecht" (inside E26)
E52. BusinessObject "Ingezetene" (inside E26)
E53. BusinessObject "Vastgoed Contract"
E54. BusinessObject "ZakelijkRecht" (inside E26)
E55. BusinessObject "AanvraagOfMelding"
E56. BusinessObject "KadastraleOnroerendeZaakAantekening" (inside E26)
E57. BusinessObject "KadastraleOnroerendeZaak" (inside E26)
E58. BusinessObject "Pand" (inside E26)
E59. BusinessObject "AdresseerbaarObjectAanduiding" (inside E26)
E60. BusinessObject "Verblijfsobject" (inside E26)
E61. BusinessObject "GebouwdObject" (inside E26)
E62. BusinessObject "KadastraalPerceel" (inside E26)
E63. BusinessObject "Vestiging" (inside E26)
E64. BusinessObject "MaatschappelijkeActiviteit" (inside E26)
E65. BusinessObject "NatuurlijkPersoon" (inside E26)
E66. BusinessObject "NietNatuurlijkPersoon" (inside E26)
E67. BusinessObject "Appartementsrechtsplitsing" (inside E26)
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

Relationships:
R1. Association with isDirected=true from E33 to E40 "ligt in"
R2. Association with isDirected=true from E40 to E40 "is overgegaan in"
R3. Association with isDirected=true from E32 to E33 "ligt in"
R4. Association with isDirected=true from E41 to E57 "bevat"
R5. Association with isDirected=true from E41 to E38 "ligt aan"
R6. Association with isDirected=true from E57 to E57 "gerelateerd"
R7. Association with isDirected=true from E57 to E57 "is ontstaan uit andere kadastrale onroerende zaak bij"
R8. Specialization from E57 to E1
R9. Association with isDirected=true from E57 to E77 "heeft"
R10. Association with isDirected=true from E38 to E39 "ligt in"
R11. Association with isDirected=true from E45 to E58 "bestaat uit"
R12. Association with isDirected=true from E45 to E48 "bestaat uit"
R13. Association with isDirected=true from E45 to E41 "is onderdeel van"
R14. Association with isDirected=true from E39 to E40 "ligt in"
R15. Association with isDirected=true from E60 to E58 "maakt deel uit van"
R16. Specialization from E60 to E59 "is specialisatie van"
R17. Association with isDirected=true from E60 to E75 "heeft"
R18. Specialization from E60 to E61 "is specialisatie van"
R19. Association with isDirected=true from E58 to E32 "zonder verblijfsobject ligt in"
R20. Specialization from E58 to E88
R21. Association with isDirected=true from E58 to E75 "heeft"
R22. Specialization from E61 to E48 "is specialisatie van"
R23. Association with isDirected=true from E61 to E73 "heeft"
R24. Specialization from E49 to E57 "is specialisatie van"
R25. Association with isDirected=true from E28 to E28 "Ouder 1"
R26. Association with isDirected=true from E28 to E10 "heeft uitkering"
R27. Association with isDirected=true from E28 to E8 "gezaghebbende"
R28. Specialization from E28 to E65 "is specialisatie van"
R29. Association with isDirected=true from E28 to E28 "Ouder 2"
R30. Association with isDirected=true from E28 to E12 "heeft financiele situatie"
R31. Association with isDirected=true from E28 to E42 "heeft als adres"
R32. Association with isDirected=true from E28 to E14
R33. Association with isDirected=true from E28 to E43
R34. Association with isDirected=true from E28 to E36 "is verstrekt aan"
R35. Specialization from E42 to E1
R36. Association with isDirected=true from E42 to E59 "heeft als hoofdadres"
R37. Association with isDirected=true from E42 to E32 "ligt in"
R38. Association with isDirected=true from E42 to E19 "verwijst naar"
R39. Association with isDirected=true from E42 to E39 "ligt in"
R40. Association with isDirected=true from E42 to E38 "ligt aan"
R41. Association with isDirected=true from E42 to E59 "heeft als nevenadres"
R42. Association with isDirected=true from E43 to E42
R43. Specialization from E65 to E47 "is specialisatie van"
R44. Association with isDirected=true from E65 to E6 "maakt onderdeel uit van"
R45. Association with isDirected=true from E65 to E71 "maakt deel uit van"
R46. Association with isDirected=true from E65 to E27 "heeft"
R47. Association with isDirected=true from E29 to E28 "heeft"
R48. Association with isDirected=true from E52 to E35 "heeft"
R49. Specialization from E52 to E28 "is specialisatie van"
R50. Association with isDirected=true from E54 to E54 "is belast met"
R51. Association with isDirected=true from E54 to E57 "rust op"
R52. Association with isDirected=true from E54 to E50 "is beperkt tot"
R53. Association with isDirected=true from E50 to E54 "heeft betrekking op"
R54. Association with isDirected=true from E51 to E57 "rust op"
R55. Association with isDirected=true from E51 to E50 "bezwaart"
R56. Association with isDirected=true from E47 to E2 "projectleider"
R57. Association with isDirected=true from E47 to E74 "betrokkenen"
R58. Association with isDirected=true from E47 to E50 "heeft"
R59. Association with isDirected=true from E47 to E3 "aanvrager"
R60. Association with isDirected=true from E48 to E48 "is ontstaan uit / overgegaan in"
R61. Specialization from E48 to E1
R62. Association with isDirected=true from E64 to E65 "is functionaris van"
R63. Association with isDirected=true from E64 to E47 "heeft als eigenaar"
R64. Association with isDirected=true from E66 to E8 "gezaghebbende"
R65. Association with isDirected=true from E66 to E63 "heeft"
R66. Specialization from E66 to E47 "is specialisatie van"
R67. Association with isDirected=true from E66 to E65 "contactpersoon"
R68. Specialization from E62 to E57 "is specialisatie van"
R69. Association with isDirected=true from E56 to E57 "heeft betrekking op"
R70. Association with isDirected=true from E63 to E48 "heeft hoofdlocatie in of op"
R71. Association with isDirected=true from E63 to E42 "heeft als locatie-adres"
R72. Association with isDirected=true from E63 to E70 "heeft"
R73. Association with isDirected=true from E63 to E64 "is hoofdvestiging van"
R74. Association with isDirected=true from E63 to E64 "betreft uitoefening van activiteiten door"
R75. Association with isDirected=true from E63 to E48 "heeft nevenlocatie in of op"
R76. Specialization from E34 to E48 "is specialisatie van"
R77. Specialization from E31 to E1
R78. Specialization from E37 to E42 "is specialisatie van"
R79. Association with isDirected=true from E23 to E60 "is gevestigd in"
R80. Association with isDirected=true from E23 to E33 "bedient"
R81. Association with isDirected=true from E24 to E33 "valt binnen"
R82. Association with isDirected=true from E24 to E32 "ligt in"
R83. Association with isDirected=true from E19 to E41 "heeft"
R84. Association with isDirected=true from E20 to E40 "is gekoppeld aan"
R85. Association with isDirected=true from E25 to E40 "onder verantwoordelijkheid van"
R86. Association with isDirected=true from E75 to E62 "betreft"
R87. Association with isDirected=true from E75 to E57 "betreft"
R88. Association with isDirected=true from E75 to E58 "betreft"
R89. Association with isDirected=true from E8 to E28 "betreft"
R90. Specialization from E16 to E28
R91. Specialization from E18 to E28
R92. Specialization from E22 to E28
R93. Specialization from E76 to E54
R94. Association with isDirected=true from E74 to E57 "betreft"
R95. Association with isDirected=true from E74 to E54 "heeft betrekking op"
R96. Association with isDirected=true from E3 to E47 "verstrekker"
R97. Specialization from E4 to E47
R98. Association with isDirected=true from E30 to E47 "is"
R99. Association with isDirected=true from E46 to E52
R100. Association with isDirected=true from E46 to E47 "houder"
R101. Association with isDirected=true from E44 to E47 "projectleider"
R102. Specialization from E5 to E47
R103. Specialization from E7 to E47
R104. Specialization from E9 to E47
R105. Association with isDirected=true from E53 to E47 "heeft"
R106. Specialization from E11 to E47
R107. Specialization from E13 to E47
R108. Specialization from E15 to E47
R109. Specialization from E17 to E47
R110. Specialization from E21 to E47
R111. Association with isDirected=true from E106 to E66 "is"
R112. Specialization from E106 to E47
R113. Association with isDirected=true from E106 to E65 "is"
R114. Specialization from E68 to E47
R115. Specialization from E78 to E47
R116. Specialization from E84 to E47
R117. Specialization from E89 to E47
R118. Specialization from E93 to E47
R119. Association with isDirected=true from E55 to E47 "melder"
R120. Specialization from E97 to E47
R121. Specialization from E100 to E47
R122. Specialization from E103 to E47
R123. Association with isDirected=true from E1 to E32 "is"
R124. Association with isDirected=true from E1 to E38 "is"
R125. Association with isDirected=true from E1 to E29 "is"
R126. Association with isDirected=true from E1 to E64 "is"
R127. Association with isDirected=true from E1 to E57 "is"
R128. Association with isDirected=true from E1 to E58 "is"
R129. Association with isDirected=true from E1 to E62 "is"
R130. Association with isDirected=true from E1 to E65 "is"
R131. Association with isDirected=true from E1 to E52 "Is"
R132. Association with isDirected=true from E1 to E66 "is"
R133. Association with isDirected=true from E83 to E38 "betreft"
R134. Association with isDirected=true from E83 to E58 "betreft"
R135. Association with isDirected=true from E83 to E57 "betreft"
R136. Specialization from E80 to E63
R137. Specialization from E86 to E63
R138. Specialization from E69 to E66
R139. Specialization from E79 to E66
R140. Specialization from E85 to E66
R141. Specialization from E90 to E66
R142. Specialization from E94 to E66
R143. Association with isDirected=true from E6 to E42 "heeft als adres"
R144. Specialization from E81 to E65
R145. Specialization from E87 to E65 "is een"
R146. Association with isDirected=true from E91 to E65 "is"
R147. Specialization from E92 to E65
R148. Association with isDirected=true from E95 to E65 "heeft"
R149. Specialization from E96 to E65
R150. Association with isDirected=true from E98 to E65 "betreft"
R151. Association with isDirected=true from E101 to E65 "heeft"
R152. Specialization from E99 to E65
R153. Specialization from E102 to E65
R154. Association with isDirected=true from E104 to E65 "melder"
R155. Specialization from E105 to E65
R156. Association with isDirected=true from E107 to E65 "betreft"
R157. Association with isDirected=true from E107 to E65 "betrokkenen"
R158. Association with isDirected=true from E109 to E65 "informering"
R159. Specialization from E108 to E65
R160. Specialization from E72 to E52
R161. Specialization from E82 to E52
