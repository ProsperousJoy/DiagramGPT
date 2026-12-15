Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 57 elemen dan 165 hubungan.
Judul: Financiën

Elemen:
E1. Grouping "Informatiedomeinmodel Financiën"
E2. Grouping "Legenda informatiedomeinen"
E3. Label "Organisatie" (di dalam E2)
E4. Label "Financiën" (di dalam E2)
E5. DataObject "Lening" (di dalam E1)
E6. DataObject "Crediteur" (di dalam E1)
E7. Label "Projectontwikkeling" (di dalam E2)
E8. Label "Relaties" (di dalam E2)
E9. DataObject "Betaalgegeven" (di dalam E1)
E10. Label "Overeenkomsten" (di dalam E2)
E11. Label "Vastgoed" (di dalam E2)
E12. Label "Dossier" (di dalam E2)
E13. Label "Onderhoud" (di dalam E2)
E14. DataObject "BtwAangifte" (di dalam E1)
E15. Label "Woonruimteverdeling" (di dalam E2)
E16. Label "Energie" (di dalam E2)
E17. Label "Kwaliteit" (di dalam E2)
E18. Label "Algemeen" (di dalam E2)
E19. DataObject "Relatie" (di dalam E1)
E20. DataObject "Inkoopopdracht" (di dalam E1)
E21. DataObject "InkoopopdrachtRegel" (di dalam E1)
E22. DataObject "Grootboekrekening" (di dalam E1)
E23. DataObject "ToegelatenInstelling" (di dalam E1)
E24. DataObject "Aanbesteding" (di dalam E1)
E25. DataObject "ExterneIncassoActie" (di dalam E1)
E26. DataObject "FinancieelBedrijf" (di dalam E1)
E27. DataObject "Begroting" (di dalam E1)
E28. DataObject "Debiteur" (di dalam E1)
E29. DataObject "ExterneIncasso" (di dalam E1)
E30. DataObject "Betaalwijze" (di dalam E1)
E31. DataObject "Incassomachtiging" (di dalam E1)
E32. DataObject "BoekjaarPeriode" (di dalam E1)
E33. DataObject "Boekjaar" (di dalam E1)
E34. DataObject "Overeenkomst" (di dalam E1)
E35. DataObject "Boeking" (di dalam E1)
E36. DataObject "Huurgeschil" (di dalam E1)
E37. DataObject "BoekjaarPeriodesaldo" (di dalam E1)
E38. DataObject "Verbijzondering" (di dalam E1)
E39. DataObject "Boekingdetail" (di dalam E1)
E40. DataObject "Verkoopfactuur" (di dalam E1)
E41. DataObject "Inkoopfactuur" (di dalam E1)
E42. DataObject "Betalingsregeling" (di dalam E1)
E43. DataObject "Grootboekmutatie" (di dalam E1)
E44. DataObject "Factuur" (di dalam E1)
E45. DataObject "BetalingsregelingTermijn" (di dalam E1)
E46. DataObject "BtwTarief" (di dalam E1)
E47. DataObject "Aflettering" (di dalam E1)
E48. DataObject "IncassoOpdracht" (di dalam E1)
E49. DataObject "Factuurregel" (di dalam E1)
E50. DataObject "BankafschriftRegel" (di dalam E1)
E51. DataObject "Inkoopfactuurregel" (di dalam E1)
E52. DataObject "Factuurbetaling" (di dalam E1)
E53. DataObject "Betaalopdracht" (di dalam E1)
E54. DataObject "Bankafschrift" (di dalam E1)
E55. DataObject "Prijsaanpassing" (di dalam E1)
E56. DataObject "Offerteregel" (di dalam E1)
E57. DataObject "Offerte" (di dalam E1)

Hubungan:
R1. Association dengan isDirected=true dari E33 ke E32 "boekjaarperiodes"
R2. Association dengan isDirected=true dari E33 ke E26 "bedrijf"
R3. Association dengan isDirected=true dari E35 ke E9 "organisatieBetaalgegeven"
R4. Association dengan isDirected=true dari E35 ke E9 "betaalgegeven"
R5. Association dengan isDirected=true dari E35 ke E34 "overeenkomst"
R6. Association dengan isDirected=true dari E35 ke E36 "huurgeschil"
R7. Association dengan isDirected=true dari E35 ke E48 "incassoOpdracht"
R8. Association dengan isDirected=true dari E35 ke E50 "bankafschriftRegel"
R9. Association dengan isDirected=true dari E35 ke E14 "btwAangiftes"
R10. Association dengan isDirected=true dari E35 ke E42 "betalingsregelingen"
R11. Association dengan isDirected=true dari E35 ke E47 "aflettering"
R12. Association dengan isDirected=true dari E35 ke E47 "afletteringen"
R13. Association dengan isDirected=true dari E35 ke E28 "debiteur"
R14. Association dengan isDirected=true dari E35 ke E43 "grootboekmutatie"
R15. Association dengan isDirected=true dari E35 ke E31 "incassomachtiging"
R16. Association dengan isDirected=true dari E35 ke E39 "boekingdetails"
R17. Association dengan isDirected=true dari E35 ke E29 "externeIncassos"
R18. Association dengan isDirected=true dari E35 ke E38 "verbijzondering"
R19. Association dengan isDirected=true dari E35 ke E6 "crediteur"
R20. Association dengan isDirected=true dari E41 ke E20 "inkoopopdracht"
R21. Association dengan isDirected=true dari E41 ke E6 "crediteur"
R22. Specialization dari E41 ke E44
R23. Association dengan isDirected=true dari E29 ke E34 "overeenkomst"
R24. Association dengan isDirected=true dari E29 ke E19 "relatie"
R25. Association dengan isDirected=true dari E29 ke E25 "externeincassoacties"
R26. Association dengan isDirected=true dari E29 ke E28 "debiteur"
R27. Association dengan isDirected=true dari E29 ke E35 "boekingen"
R28. Association dengan isDirected=true dari E39 ke E46 "btwTarief"
R29. Association dengan isDirected=true dari E39 ke E38 "verbijzondering"
R30. Association dengan isDirected=true dari E39 ke E43 "grootboekmutatie"
R31. Association dengan isDirected=true dari E39 ke E22 "grootboekrekening"
R32. Association dengan isDirected=true dari E31 ke E9 "rekening"
R33. Association dengan isDirected=true dari E31 ke E28 "debiteur"
R34. Association dengan isDirected=true dari E31 ke E35 "boekingen"
R35. Association dengan isDirected=true dari E22 ke E27 "begrotingen"
R36. Association dengan isDirected=true dari E22 ke E37 "boekjaarPeriodesaldos"
R37. Association dengan isDirected=true dari E22 ke E21 "inkoopopdrachtRegels"
R38. Association dengan isDirected=true dari E22 ke E26 "bedrijf"
R39. Association dengan isDirected=true dari E22 ke E39 "boekingdetails"
R40. Association dengan isDirected=true dari E26 ke E19 "relaties"
R41. Association dengan isDirected=true dari E26 ke E6 "crediteuren"
R42. Association dengan isDirected=true dari E26 ke E14 "btwAangiftes"
R43. Association dengan isDirected=true dari E26 ke E38 "verbijzonderingen"
R44. Association dengan isDirected=true dari E26 ke E28 "debiteuren"
R45. Association dengan isDirected=true dari E26 ke E26 "consolidatieBedrijf"
R46. Association dengan isDirected=true dari E26 ke E22 "grootboekrekeningen"
R47. Association dengan isDirected=true dari E26 ke E33 "boekjaren"
R48. Association dengan isDirected=true dari E53 ke E19 "relatie"
R49. Association dengan isDirected=true dari E53 ke E50 "bankafschriftRegels"
R50. Association dengan isDirected=true dari E53 ke E52 "factuurBetalingen"
R51. Association dengan isDirected=true dari E53 ke E43 "grootboekmutaties"
R52. Association dengan isDirected=true dari E43 ke E49 "factuurRegels"
R53. Association dengan isDirected=true dari E43 ke E44 "facturen"
R54. Association dengan isDirected=true dari E43 ke E48 "incassoOpdrachten"
R55. Association dengan isDirected=true dari E43 ke E37 "boekjaarPeriodesaldo"
R56. Association dengan isDirected=true dari E43 ke E52 "inkoopfactuurBetalingen"
R57. Association dengan isDirected=true dari E43 ke E20 "inkoopopdrachten"
R58. Association dengan isDirected=true dari E43 ke E46 "btwTarieven"
R59. Association dengan isDirected=true dari E43 ke E21 "inkoopopdrachtRegels"
R60. Association dengan isDirected=true dari E43 ke E22 "grootboekrekening"
R61. Association dengan isDirected=true dari E43 ke E35 "boekingen"
R62. Association dengan isDirected=true dari E43 ke E53 "betaalopdrachten"
R63. Association dengan isDirected=true dari E43 ke E39 "boekingdetails"
R64. Association dengan isDirected=true dari E43 ke E38 "verbijzondering"
R65. Association dengan isDirected=true dari E45 ke E42 "betalingsregeling"
R66. Association dengan isDirected=true dari E51 ke E55 "toeslag"
R67. Association dengan isDirected=true dari E51 ke E55 "korting"
R68. Association dengan isDirected=true dari E51 ke E46 "btwTarief"
R69. Association dengan isDirected=true dari E32 ke E27 "begrotingen"
R70. Association dengan isDirected=true dari E32 ke E37 "boekjaarperiodesaldos"
R71. Association dengan isDirected=true dari E32 ke E33 "boekjaar"
R72. Association dengan isDirected=true dari E28 ke E9 "rekeningen"
R73. Association dengan isDirected=true dari E28 ke E19 "relatie"
R74. Association dengan isDirected=true dari E28 ke E31 "incassomachtigingen"
R75. Association dengan isDirected=true dari E28 ke E35 "boekingen"
R76. Association dengan isDirected=true dari E28 ke E26 "bedrijf"
R77. Association dengan isDirected=true dari E47 ke E35 "huurboeking"
R78. Association dengan isDirected=true dari E47 ke E35 "tegenHuurBoeking"
R79. Association dengan isDirected=true dari E38 ke E49 "factuurregels"
R80. Association dengan isDirected=true dari E38 ke E27 "begroting"
R81. Association dengan isDirected=true dari E38 ke E37 "boekjaarperiodesaldos"
R82. Association dengan isDirected=true dari E38 ke E26 "bedrijf"
R83. Association dengan isDirected=true dari E38 ke E39 "boekingdetails"
R84. Association dengan isDirected=true dari E38 ke E43 "grootboekmutaties"
R85. Association dengan isDirected=true dari E38 ke E35 "boekingen"
R86. Association dengan isDirected=true dari E42 ke E9 "organisatieBetaalgegeven"
R87. Association dengan isDirected=true dari E42 ke E28 "debiteur"
R88. Association dengan isDirected=true dari E42 ke E45 "termijnen"
R89. Association dengan isDirected=true dari E42 ke E35 "boekingen"
R90. Association dengan isDirected=true dari E42 ke E30 "betaalwijze"
R91. Association dengan isDirected=true dari E21 ke E49 "factuurregels"
R92. Association dengan isDirected=true dari E21 ke E20 "inkoopopdracht"
R93. Association dengan isDirected=true dari E21 ke E22 "grootboekrekening"
R94. Association dengan isDirected=true dari E21 ke E43 "grootboekmutatie"
R95. Association dengan isDirected=true dari E14 ke E35 "boekingen"
R96. Association dengan isDirected=true dari E14 ke E26 "bedrijf"
R97. Association dengan isDirected=true dari E46 ke E49 "factuurRegels"
R98. Association dengan isDirected=true dari E46 ke E43 "grootboekmutaties"
R99. Association dengan isDirected=true dari E46 ke E39 "boekingdetails"
R100. Association dengan isDirected=true dari E6 ke E9 "gRekening"
R101. Association dengan isDirected=true dari E6 ke E9 "rekeningen"
R102. Association dengan isDirected=true dari E6 ke E19 "relatie"
R103. Association dengan isDirected=true dari E6 ke E41 "facturen"
R104. Association dengan isDirected=true dari E6 ke E26 "bedrijf"
R105. Association dengan isDirected=true dari E6 ke E35 "boekingen"
R106. Association dengan isDirected=true dari E20 ke E44 "facturen"
R107. Association dengan isDirected=true dari E20 ke E9 "fiatteur"
R108. Association dengan isDirected=true dari E20 ke E21 "inkoopopdrachtRegels"
R109. Association dengan isDirected=true dari E20 ke E6 "crediteur"
R110. Association dengan isDirected=true dari E20 ke E43 "grootboekmutaties"
R111. Association dengan isDirected=true dari E52 ke E44 "factuur"
R112. Association dengan isDirected=true dari E52 ke E9 "rekening / rekeningBetaling"
R113. Association dengan isDirected=true dari E52 ke E50 "bankafschriftRegel"
R114. Association dengan isDirected=true dari E52 ke E53 "betaalopdracht"
R115. Association dengan isDirected=true dari E52 ke E43 "grootboekmutatie"
R116. Association dengan isDirected=true dari E37 ke E38 "verbijzonderingen"
R117. Association dengan isDirected=true dari E37 ke E32 "boekjaarPeriode"
R118. Association dengan isDirected=true dari E37 ke E22 "grootboekrekening"
R119. Association dengan isDirected=true dari E37 ke E43 "grootboekmutaties"
R120. Association dengan isDirected=true dari E27 ke E22 "grootboekrekeningen"
R121. Association dengan isDirected=true dari E27 ke E38 "verbijzonderingen"
R122. Association dengan isDirected=true dari E27 ke E32 "periode"
R123. Association dengan isDirected=true dari E25 ke E19 "relatie"
R124. Association dengan isDirected=true dari E25 ke E29 "externeIncasso"
R125. Association dengan isDirected=true dari E57 ke E56 "regels"
R126. Association dengan isDirected=true dari E57 ke E19 "relaties"
R127. Specialization dari E23 ke E26
R128. Association dengan isDirected=true dari E54 ke E9 "rekening"
R129. Association dengan isDirected=true dari E54 ke E19 "relatie"
R130. Association dengan isDirected=true dari E54 ke E50 "bankafschriftregels"
R131. Association dengan isDirected=true dari E50 ke E9 "rekening"
R132. Association dengan isDirected=true dari E50 ke E48 "incassoOpdrachten"
R133. Association dengan isDirected=true dari E50 ke E54 "bankafschrift"
R134. Association dengan isDirected=true dari E50 ke E35 "boekingen"
R135. Association dengan isDirected=true dari E50 ke E53 "betaalopdracht"
R136. Association dengan isDirected=true dari E50 ke E52 "factuurBetalingen"
R137. Association dengan isDirected=true dari E48 ke E9 "rekening"
R138. Association dengan isDirected=true dari E48 ke E19 "relatie"
R139. Association dengan isDirected=true dari E48 ke E50 "bankafschriftRegels"
R140. Association dengan isDirected=true dari E48 ke E35 "boekingen"
R141. Association dengan isDirected=true dari E48 ke E43 "grootboekmutatie"
R142. Association dengan isDirected=true dari E24 ke E34 "overeenkomst"
R143. Association dengan isDirected=true dari E34 ke E30 "betaalwijzen"
R144. Association dengan isDirected=true dari E9 ke E31 "incassomachtigingen"
R145. Association dengan isDirected=true dari E5 ke E6 "financier"
R146. Association dengan isDirected=true dari E5 ke E19 "relaties"
R147. Association dengan isDirected=true dari E56 ke E55 "toeslag"
R148. Association dengan isDirected=true dari E56 ke E55 "korting"
R149. Association dengan isDirected=true dari E56 ke E46 "btwTarief"
R150. Association dengan isDirected=true dari E56 ke E57 "offerte"
R151. Association dengan isDirected=true dari E30 ke E9 "betaalgegeven"
R152. Association dengan isDirected=true dari E30 ke E31 "incassomachtiging"
R153. Association dengan isDirected=true dari E44 ke E49 "regels"
R154. Association dengan isDirected=true dari E44 ke E52 "factuur"
R155. Association dengan isDirected=true dari E44 ke E43 "grootboekmutaties"
R156. Association dengan isDirected=true dari E44 ke E55 "toeslag"
R157. Association dengan isDirected=true dari E44 ke E55 "korting"
R158. Association dengan isDirected=true dari E44 ke E14 "btwAangifte"
R159. Association dengan isDirected=true dari E49 ke E38 "verbijzonderingen"
R160. Association dengan isDirected=true dari E49 ke E22 "grootboekrekening"
R161. Association dengan isDirected=true dari E49 ke E43 "grootboekmutaties"
R162. Association dengan isDirected=true dari E49 ke E44 "factuur"
R163. Specialization dari E49 ke E51
R164. Association dengan isDirected=true dari E40 ke E28 "debiteur"
R165. Specialization dari E40 ke E44
