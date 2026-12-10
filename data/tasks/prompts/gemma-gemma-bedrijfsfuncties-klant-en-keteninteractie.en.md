Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 105 elements and 51 relationships.
Title: Bedrijfsfuncties ‘klant- en keteninteractie’

Elements:
E1. Label "Bedrijfsfuncties klant en keteninteractie"
E2. Label "Applicatiefuncties"
E3. Label "Bedrijfsfuncties binnen 'klant en keteninteractie' i.r.t. benodigde applicatiefuncties en componenten"
E4. Label "Referentiecomponenten"
E5. BusinessFunction "Klant- en keteninteractie"
E6. BusinessFunction "Informering" (inside E5)
E7. ApplicationService "Beschikbaarstellen van informatieobjecten"
E8. ApplicationComponent "Archiefportaalcomponent"
E9. BusinessFunction "Openbare informering" (inside E6)
E10. ApplicationComponent "Webcontentpublicatie- en beheercomponent"
E11. ApplicationService "Tonen van (web)content"
E12. ApplicationComponent "Sociale mediacomponent"
E13. Container "Belanghebbenden"
E14. ApplicationComponent "Producten-en-dienstencataloguscomponent"
E15. BusinessActor "Burger" (inside E13)
E16. BusinessFunction "Vertrouwelijke informering" (inside E6)
E17. ApplicationService "Tonen en bijwerken lopende zaken en mijn gegevens"
E18. BusinessActor "Bedrijf" (inside E13)
E19. ApplicationService "Tonen persoonsgegevens gebruik"
E20. ApplicationComponent "Mijngemeentecomponent"
E21. BusinessFunction "Gepersonaliseerde informering" (inside E6)
E22. BusinessActor "Instelling" (inside E13)
E23. ApplicationComponent "Klantgeleidingcomponent"
E24. BusinessFunction "Klantgeleiding" (inside E6)
E25. ApplicationService "Geleiden van klanten"
E26. ApplicationComponent "Zoekmachinecomponent"
E27. BusinessRole "Onderdaan" (inside E13)
E28. BusinessRole "Wijkbewoner" (inside E13)
E29. BusinessFunction "Contactbeheer" (inside E5)
E30. ApplicationService "Maken van afspraken"
E31. ApplicationComponent "Afsprakenbeheercomponent"
E32. BusinessFunction "Aanmaken c.q. wijzigen klantafspraak" (inside E29)
E33. BusinessRole "Kiezer" (inside E13)
E34. BusinessFunction "Afhandeling klantcontactmoment" (inside E29)
E35. BusinessInterface "Kanaal (nieuw)"
E36. ApplicationService "Beheren van klantcontacten"
E37. ApplicationComponent "Relatiebeheercomponent (CRM)"
E38. BusinessRole "Klant" (inside E13)
E39. BusinessFunction "Ontvangst" (inside E5)
E40. BusinessRole "Belastingbetaler" (inside E13)
E41. ApplicationComponent "E-formulieren publicatie-en-beheercomponent"
E42. BusinessFunction "Indiening c.q. wijziging aanvraag" (inside E39)
E43. BusinessRole "Partner" (inside E13)
E44. BusinessFunction "Vormacceptatie" (inside E39)
E45. ApplicationService "Toetsen van voorwaarden"
E46. BusinessFunction "Voorwaardentoetsing" (inside E39)
E47. ApplicationService "Ondersteunen van vraag-antwoord dialoog"
E48. BusinessFunction "Zelfredzaamheidbepaling" (inside E39)
E49. ApplicationService "Indienen aanvraag en tonen ontvangstbevestiging"
E50. ApplicationComponent "Onlinebetalingcomponent"
E51. ApplicationService "Afrekenen van producten en diensten"
E52. BusinessFunction "Verstrekking rechten en plichten" (inside E39)
E53. BusinessFunction "Informatieextractie en opslag" (inside E39)
E54. ApplicationService "Digitaliseren van documenten"
E55. BusinessFunction "Identiteitvaststelling" (inside E39)
E56. ApplicationService "Genereren van documenten"
E57. ApplicationComponent "Documentcreatiecomponent"
E58. BusinessFunction "Autorisatievaststelling" (inside E39)
E59. ApplicationComponent "Documentregistratiecomponent"
E60. ApplicationService "Registreren en delen van documenten"
E61. BusinessFunction "Verstrekking" (inside E5)
E62. ApplicationService "Registreren en delen van identiteiten en autorisaties"
E63. ApplicationComponent "Gebruikersbeheercomponent"
E64. BusinessFunction "Documentcreatie" (inside E61)
E65. ApplicationComponent "Scanning-en-imagingcomponent"
E66. BusinessFunction "Afrekening" (inside E39)
E67. BusinessFunction "Output-opmaak" (inside E61)
E68. ApplicationService "Formatteren en routeren van procesoutput"
E69. ApplicationComponent "Outputmanagementcomponent"
E70. BusinessFunction "Output-verzending" (inside E61)
E71. ApplicationService "Digitaal ondertekenen documenten"
E72. BusinessFunction "Waarmerking" (inside E61)
E73. ApplicationComponent "Digitale-handtekeningcomponent"
E74. BusinessFunction "Output archivering" (inside E61)
E75. ApplicationService "Archiveren van informatieobjecten"
E76. ApplicationComponent "Archiefbeheercomponent"
E77. BusinessFunction "Uitbetaling" (inside E61)
E78. BusinessFunction "Verstrekking voorzieningen" (inside E61)
E79. BusinessFunction "Klantenservice" (inside E5)
E80. BusinessFunction "Klantondersteuning" (inside E79)
E81. BusinessFunction "Klantfeedback verzameling" (inside E79)
E82. ApplicationComponent "Klantfeedbackcomponent"
E83. ApplicationService "Klanttevredenheidsmeting en analyse"
E84. ApplicationComponent "Klanttevredenheidcomponent"
E85. BusinessFunction "Klanttevredenheids meting" (inside E79)
E86. BusinessFunction "Dienstverlening serviceniveau meting" (inside E79)
E87. BusinessFunction "Zelfredzaamheidstimulering" (inside E5)
E88. BusinessFunction "Burgerinitiatieven facilitering" (inside E99)
E89. ApplicationService "Ontsluiten van kennis"
E90. BusinessFunction "Kennis beschikbaarstelling" (inside E87)
E91. ApplicationComponent "Kennisbeheercomponent"
E92. BusinessFunction "Vraag en aanbod matching" (inside E87)
E93. ApplicationService "Matchen van vraag en aanbod"
E94. ApplicationComponent "Buurtmarktplaatscomponent"
E95. BusinessFunction "Signaalverwerking" (inside E5)
E96. BusinessFunction "Signalen detectie en ontvangst" (inside E95)
E97. BusinessFunction "Signalen bewerking" (inside E95)
E98. BusinessFunction "Signalen routering" (inside E95)
E99. BusinessFunction "Samenwerking en participatie" (inside E5)
E100. ApplicationService "Ondersteunen van burgerparticipatie"
E101. ApplicationComponent "Cocreatiecomponent"
E102. BusinessFunction "Beleid cocreatie (nieuw)" (inside E99)
E103. ApplicationComponent "Samenwerkingscomponent"
E104. ApplicationService "Ondersteunen van digitaal samenwerken"
E105. BusinessFunction "Algemene online samenwerking facilitering" (inside E99)

Relationships:
R1. Serving from E5 to E35
R2. Serving from E35 to E27
R3. Serving from E35 to E28
R4. Serving from E35 to E33
R5. Serving from E35 to E38
R6. Serving from E35 to E40
R7. Serving from E35 to E43
R8. Serving from E25 to E24
R9. Realization from E23 to E25
R10. Realization from E20 to E17
R11. Realization from E10 to E11
R12. Realization from E8 to E7
R13. Realization from E12 to E11
R14. Realization from E14 to E25
R15. Realization from E14 to E11
R16. Serving from E17 to E16
R17. Serving from E49 to E39
R18. Serving from E45 to E46
R19. Realization from E31 to E30
R20. Serving from E30 to E32
R21. Serving from E36 to E34
R22. Realization from E37 to E36
R23. Serving from E62 to E55
R24. Serving from E62 to E58
R25. Realization from E63 to E62
R26. Serving from E51 to E66
R27. Serving from E56 to E53
R28. Serving from E56 to E64
R29. Serving from E60 to E53
R30. Serving from E75 to E53
R31. Serving from E75 to E74
R32. Realization from E57 to E56
R33. Realization from E59 to E60
R34. Realization from E76 to E75
R35. Serving from E68 to E67
R36. Serving from E68 to E70
R37. Serving from E71 to E72
R38. Realization from E73 to E71
R39. Realization from E69 to E68
R40. Serving from E54 to E53
R41. Realization from E65 to E54
R42. Realization from E84 to E83
R43. Serving from E83 to E85
R44. Realization from E91 to E89
R45. Realization from E94 to E93
R46. Serving from E89 to E90
R47. Serving from E93 to E92
R48. Realization from E101 to E100
R49. Realization from E103 to E104
R50. Serving from E100 to E88
R51. Serving from E104 to E105
