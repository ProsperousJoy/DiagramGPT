Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 57 elements and 165 relationships.
Title: Financiën

Elements:
E1. Grouping "Informatiedomeinmodel Financiën"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (inside E2)
E4. Label "Financiën" (inside E2)
E5. DataObject "Lening" (inside E1)
E6. DataObject "Crediteur" (inside E1)
E7. Label "Projectontwikkeling" (inside E2)
E8. Label "Relaties" (inside E2)
E9. DataObject "Betaalgegeven" (inside E1)
E10. Label "Overeenkomsten" (inside E2)
E11. Label "Vastgoed" (inside E2)
E12. Label "Dossier" (inside E2)
E13. Label "Onderhoud" (inside E2)
E14. DataObject "BtwAangifte" (inside E1)
E15. Label "Woonruimteverdeling" (inside E2)
E16. Label "Energie" (inside E2)
E17. Label "Kwaliteit" (inside E2)
E18. Label "Algemeen" (inside E2)
E19. DataObject "Relatie" (inside E1)
E20. DataObject "Inkoopopdracht" (inside E1)
E21. DataObject "InkoopopdrachtRegel" (inside E1)
E22. DataObject "Grootboekrekening" (inside E1)
E23. DataObject "ToegelatenInstelling" (inside E1)
E24. DataObject "Aanbesteding" (inside E1)
E25. DataObject "ExterneIncassoActie" (inside E1)
E26. DataObject "FinancieelBedrijf" (inside E1)
E27. DataObject "Begroting" (inside E1)
E28. DataObject "Debiteur" (inside E1)
E29. DataObject "ExterneIncasso" (inside E1)
E30. DataObject "Betaalwijze" (inside E1)
E31. DataObject "Incassomachtiging" (inside E1)
E32. DataObject "BoekjaarPeriode" (inside E1)
E33. DataObject "Boekjaar" (inside E1)
E34. DataObject "Overeenkomst" (inside E1)
E35. DataObject "Boeking" (inside E1)
E36. DataObject "Huurgeschil" (inside E1)
E37. DataObject "BoekjaarPeriodesaldo" (inside E1)
E38. DataObject "Verbijzondering" (inside E1)
E39. DataObject "Boekingdetail" (inside E1)
E40. DataObject "Verkoopfactuur" (inside E1)
E41. DataObject "Inkoopfactuur" (inside E1)
E42. DataObject "Betalingsregeling" (inside E1)
E43. DataObject "Grootboekmutatie" (inside E1)
E44. DataObject "Factuur" (inside E1)
E45. DataObject "BetalingsregelingTermijn" (inside E1)
E46. DataObject "BtwTarief" (inside E1)
E47. DataObject "Aflettering" (inside E1)
E48. DataObject "IncassoOpdracht" (inside E1)
E49. DataObject "Factuurregel" (inside E1)
E50. DataObject "BankafschriftRegel" (inside E1)
E51. DataObject "Inkoopfactuurregel" (inside E1)
E52. DataObject "Factuurbetaling" (inside E1)
E53. DataObject "Betaalopdracht" (inside E1)
E54. DataObject "Bankafschrift" (inside E1)
E55. DataObject "Prijsaanpassing" (inside E1)
E56. DataObject "Offerteregel" (inside E1)
E57. DataObject "Offerte" (inside E1)

Relationships:
R1. Association with isDirected=true from E33 to E32 "boekjaarperiodes"
R2. Association with isDirected=true from E33 to E26 "bedrijf"
R3. Association with isDirected=true from E35 to E9 "organisatieBetaalgegeven"
R4. Association with isDirected=true from E35 to E9 "betaalgegeven"
R5. Association with isDirected=true from E35 to E34 "overeenkomst"
R6. Association with isDirected=true from E35 to E36 "huurgeschil"
R7. Association with isDirected=true from E35 to E48 "incassoOpdracht"
R8. Association with isDirected=true from E35 to E50 "bankafschriftRegel"
R9. Association with isDirected=true from E35 to E14 "btwAangiftes"
R10. Association with isDirected=true from E35 to E42 "betalingsregelingen"
R11. Association with isDirected=true from E35 to E47 "aflettering"
R12. Association with isDirected=true from E35 to E47 "afletteringen"
R13. Association with isDirected=true from E35 to E28 "debiteur"
R14. Association with isDirected=true from E35 to E43 "grootboekmutatie"
R15. Association with isDirected=true from E35 to E31 "incassomachtiging"
R16. Association with isDirected=true from E35 to E39 "boekingdetails"
R17. Association with isDirected=true from E35 to E29 "externeIncassos"
R18. Association with isDirected=true from E35 to E38 "verbijzondering"
R19. Association with isDirected=true from E35 to E6 "crediteur"
R20. Association with isDirected=true from E41 to E20 "inkoopopdracht"
R21. Association with isDirected=true from E41 to E6 "crediteur"
R22. Specialization from E41 to E44
R23. Association with isDirected=true from E29 to E34 "overeenkomst"
R24. Association with isDirected=true from E29 to E19 "relatie"
R25. Association with isDirected=true from E29 to E25 "externeincassoacties"
R26. Association with isDirected=true from E29 to E28 "debiteur"
R27. Association with isDirected=true from E29 to E35 "boekingen"
R28. Association with isDirected=true from E39 to E46 "btwTarief"
R29. Association with isDirected=true from E39 to E38 "verbijzondering"
R30. Association with isDirected=true from E39 to E43 "grootboekmutatie"
R31. Association with isDirected=true from E39 to E22 "grootboekrekening"
R32. Association with isDirected=true from E31 to E9 "rekening"
R33. Association with isDirected=true from E31 to E28 "debiteur"
R34. Association with isDirected=true from E31 to E35 "boekingen"
R35. Association with isDirected=true from E22 to E27 "begrotingen"
R36. Association with isDirected=true from E22 to E37 "boekjaarPeriodesaldos"
R37. Association with isDirected=true from E22 to E21 "inkoopopdrachtRegels"
R38. Association with isDirected=true from E22 to E26 "bedrijf"
R39. Association with isDirected=true from E22 to E39 "boekingdetails"
R40. Association with isDirected=true from E26 to E19 "relaties"
R41. Association with isDirected=true from E26 to E6 "crediteuren"
R42. Association with isDirected=true from E26 to E14 "btwAangiftes"
R43. Association with isDirected=true from E26 to E38 "verbijzonderingen"
R44. Association with isDirected=true from E26 to E28 "debiteuren"
R45. Association with isDirected=true from E26 to E26 "consolidatieBedrijf"
R46. Association with isDirected=true from E26 to E22 "grootboekrekeningen"
R47. Association with isDirected=true from E26 to E33 "boekjaren"
R48. Association with isDirected=true from E53 to E19 "relatie"
R49. Association with isDirected=true from E53 to E50 "bankafschriftRegels"
R50. Association with isDirected=true from E53 to E52 "factuurBetalingen"
R51. Association with isDirected=true from E53 to E43 "grootboekmutaties"
R52. Association with isDirected=true from E43 to E49 "factuurRegels"
R53. Association with isDirected=true from E43 to E44 "facturen"
R54. Association with isDirected=true from E43 to E48 "incassoOpdrachten"
R55. Association with isDirected=true from E43 to E37 "boekjaarPeriodesaldo"
R56. Association with isDirected=true from E43 to E52 "inkoopfactuurBetalingen"
R57. Association with isDirected=true from E43 to E20 "inkoopopdrachten"
R58. Association with isDirected=true from E43 to E46 "btwTarieven"
R59. Association with isDirected=true from E43 to E21 "inkoopopdrachtRegels"
R60. Association with isDirected=true from E43 to E22 "grootboekrekening"
R61. Association with isDirected=true from E43 to E35 "boekingen"
R62. Association with isDirected=true from E43 to E53 "betaalopdrachten"
R63. Association with isDirected=true from E43 to E39 "boekingdetails"
R64. Association with isDirected=true from E43 to E38 "verbijzondering"
R65. Association with isDirected=true from E45 to E42 "betalingsregeling"
R66. Association with isDirected=true from E51 to E55 "toeslag"
R67. Association with isDirected=true from E51 to E55 "korting"
R68. Association with isDirected=true from E51 to E46 "btwTarief"
R69. Association with isDirected=true from E32 to E27 "begrotingen"
R70. Association with isDirected=true from E32 to E37 "boekjaarperiodesaldos"
R71. Association with isDirected=true from E32 to E33 "boekjaar"
R72. Association with isDirected=true from E28 to E9 "rekeningen"
R73. Association with isDirected=true from E28 to E19 "relatie"
R74. Association with isDirected=true from E28 to E31 "incassomachtigingen"
R75. Association with isDirected=true from E28 to E35 "boekingen"
R76. Association with isDirected=true from E28 to E26 "bedrijf"
R77. Association with isDirected=true from E47 to E35 "huurboeking"
R78. Association with isDirected=true from E47 to E35 "tegenHuurBoeking"
R79. Association with isDirected=true from E38 to E49 "factuurregels"
R80. Association with isDirected=true from E38 to E27 "begroting"
R81. Association with isDirected=true from E38 to E37 "boekjaarperiodesaldos"
R82. Association with isDirected=true from E38 to E26 "bedrijf"
R83. Association with isDirected=true from E38 to E39 "boekingdetails"
R84. Association with isDirected=true from E38 to E43 "grootboekmutaties"
R85. Association with isDirected=true from E38 to E35 "boekingen"
R86. Association with isDirected=true from E42 to E9 "organisatieBetaalgegeven"
R87. Association with isDirected=true from E42 to E28 "debiteur"
R88. Association with isDirected=true from E42 to E45 "termijnen"
R89. Association with isDirected=true from E42 to E35 "boekingen"
R90. Association with isDirected=true from E42 to E30 "betaalwijze"
R91. Association with isDirected=true from E21 to E49 "factuurregels"
R92. Association with isDirected=true from E21 to E20 "inkoopopdracht"
R93. Association with isDirected=true from E21 to E22 "grootboekrekening"
R94. Association with isDirected=true from E21 to E43 "grootboekmutatie"
R95. Association with isDirected=true from E14 to E35 "boekingen"
R96. Association with isDirected=true from E14 to E26 "bedrijf"
R97. Association with isDirected=true from E46 to E49 "factuurRegels"
R98. Association with isDirected=true from E46 to E43 "grootboekmutaties"
R99. Association with isDirected=true from E46 to E39 "boekingdetails"
R100. Association with isDirected=true from E6 to E9 "gRekening"
R101. Association with isDirected=true from E6 to E9 "rekeningen"
R102. Association with isDirected=true from E6 to E19 "relatie"
R103. Association with isDirected=true from E6 to E41 "facturen"
R104. Association with isDirected=true from E6 to E26 "bedrijf"
R105. Association with isDirected=true from E6 to E35 "boekingen"
R106. Association with isDirected=true from E20 to E44 "facturen"
R107. Association with isDirected=true from E20 to E9 "fiatteur"
R108. Association with isDirected=true from E20 to E21 "inkoopopdrachtRegels"
R109. Association with isDirected=true from E20 to E6 "crediteur"
R110. Association with isDirected=true from E20 to E43 "grootboekmutaties"
R111. Association with isDirected=true from E52 to E44 "factuur"
R112. Association with isDirected=true from E52 to E9 "rekening / rekeningBetaling"
R113. Association with isDirected=true from E52 to E50 "bankafschriftRegel"
R114. Association with isDirected=true from E52 to E53 "betaalopdracht"
R115. Association with isDirected=true from E52 to E43 "grootboekmutatie"
R116. Association with isDirected=true from E37 to E38 "verbijzonderingen"
R117. Association with isDirected=true from E37 to E32 "boekjaarPeriode"
R118. Association with isDirected=true from E37 to E22 "grootboekrekening"
R119. Association with isDirected=true from E37 to E43 "grootboekmutaties"
R120. Association with isDirected=true from E27 to E22 "grootboekrekeningen"
R121. Association with isDirected=true from E27 to E38 "verbijzonderingen"
R122. Association with isDirected=true from E27 to E32 "periode"
R123. Association with isDirected=true from E25 to E19 "relatie"
R124. Association with isDirected=true from E25 to E29 "externeIncasso"
R125. Association with isDirected=true from E57 to E56 "regels"
R126. Association with isDirected=true from E57 to E19 "relaties"
R127. Specialization from E23 to E26
R128. Association with isDirected=true from E54 to E9 "rekening"
R129. Association with isDirected=true from E54 to E19 "relatie"
R130. Association with isDirected=true from E54 to E50 "bankafschriftregels"
R131. Association with isDirected=true from E50 to E9 "rekening"
R132. Association with isDirected=true from E50 to E48 "incassoOpdrachten"
R133. Association with isDirected=true from E50 to E54 "bankafschrift"
R134. Association with isDirected=true from E50 to E35 "boekingen"
R135. Association with isDirected=true from E50 to E53 "betaalopdracht"
R136. Association with isDirected=true from E50 to E52 "factuurBetalingen"
R137. Association with isDirected=true from E48 to E9 "rekening"
R138. Association with isDirected=true from E48 to E19 "relatie"
R139. Association with isDirected=true from E48 to E50 "bankafschriftRegels"
R140. Association with isDirected=true from E48 to E35 "boekingen"
R141. Association with isDirected=true from E48 to E43 "grootboekmutatie"
R142. Association with isDirected=true from E24 to E34 "overeenkomst"
R143. Association with isDirected=true from E34 to E30 "betaalwijzen"
R144. Association with isDirected=true from E9 to E31 "incassomachtigingen"
R145. Association with isDirected=true from E5 to E6 "financier"
R146. Association with isDirected=true from E5 to E19 "relaties"
R147. Association with isDirected=true from E56 to E55 "toeslag"
R148. Association with isDirected=true from E56 to E55 "korting"
R149. Association with isDirected=true from E56 to E46 "btwTarief"
R150. Association with isDirected=true from E56 to E57 "offerte"
R151. Association with isDirected=true from E30 to E9 "betaalgegeven"
R152. Association with isDirected=true from E30 to E31 "incassomachtiging"
R153. Association with isDirected=true from E44 to E49 "regels"
R154. Association with isDirected=true from E44 to E52 "factuur"
R155. Association with isDirected=true from E44 to E43 "grootboekmutaties"
R156. Association with isDirected=true from E44 to E55 "toeslag"
R157. Association with isDirected=true from E44 to E55 "korting"
R158. Association with isDirected=true from E44 to E14 "btwAangifte"
R159. Association with isDirected=true from E49 to E38 "verbijzonderingen"
R160. Association with isDirected=true from E49 to E22 "grootboekrekening"
R161. Association with isDirected=true from E49 to E43 "grootboekmutaties"
R162. Association with isDirected=true from E49 to E44 "factuur"
R163. Specialization from E49 to E51
R164. Association with isDirected=true from E40 to E28 "debiteur"
R165. Specialization from E40 to E44
