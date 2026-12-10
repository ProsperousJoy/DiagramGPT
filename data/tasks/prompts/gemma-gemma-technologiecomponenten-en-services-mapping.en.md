Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 114 elements and 111 relationships.
Title: Technologiecomponenten en -services mapping

Elements:
E1. SystemSoftware "Bestandsopslagcomponent"
E2. TechnologyService "Opslagservices"
E3. TechnologyService "Bestand- en objectopslag"
E4. SystemSoftware "Objectstore"
E5. TechnologyService "Domeinnaamvertaling"
E6. SystemSoftware "DNS-component"
E7. SystemSoftware "Firewall"
E8. ApplicationComponent "Firewall component"
E9. TechnologyService "Transportbeveiliging"
E10. TechnologyService "Infrastructuurservices"
E11. TechnologyService "Netwerkservices"
E12. SystemSoftware "VPN-component"
E13. ApplicationComponent "VPN-beheercomponent"
E14. TechnologyService "Load balancing"
E15. SystemSoftware "Load balancer"
E16. SystemSoftware "Network stack"
E17. TechnologyService "Transport- en routering"
E18. SystemSoftware "Router"
E19. TechnologyService "Virtualisatie"
E20. SystemSoftware "Hypervisor"
E21. TechnologyService "Verwerkingsservices"
E22. TechnologyService "Container-ondersteuning"
E23. SystemSoftware "Container platform"
E24. TechnologyService "Bestanduitwisseling"
E25. SystemSoftware "FTP-component"
E26. SystemSoftware "API-gateway"
E27. TechnologyService "Integratieservices"
E28. TechnologyService "API-ondersteuning"
E29. SystemSoftware "API-management component"
E30. SystemSoftware "Serviceregister en -directory"
E31. ApplicationComponent "Serviceregistercomponent"
E32. ApplicationComponent "Gemeentelijke servicebuscomponent"
E33. ApplicationComponent "Notificatierouteringcomponent"
E34. ApplicationComponent "Gegevensdistributiecomponent"
E35. TechnologyService "Berichtuitwisseling"
E36. SystemSoftware "Message broker"
E37. SystemSoftware "Message queue"
E38. SystemSoftware "Event broker"
E39. SystemSoftware "Policy editor"
E40. TechnologyService "Policy-uitvoering"
E41. SystemSoftware "Policy decision point"
E42. TechnologyService "Identiteit- en toegangsbeheerservices"
E43. TechnologyService "Authenticatie"
E44. SystemSoftware "Identiteitbeheercomponent"
E45. ApplicationComponent "Gebruikersbeheercomponent"
E46. TechnologyService "Autorisatie"
E47. SystemSoftware "Toegangsbeheercomponent"
E48. SystemSoftware "Webserver"
E49. TechnologyService "Applicatie- en webhosting"
E50. SystemSoftware "Applicatieplatform"
E51. SystemSoftware "Applicatieserver"
E52. TechnologyService "Platformservices"
E53. TechnologyService "Runtime-services"
E54. TechnologyService "Zoeken"
E55. SystemSoftware "Zoeken component"
E56. TechnologyService "Regeluitvoering"
E57. SystemSoftware "Rules engine"
E58. TechnologyService "Operating systemservices"
E59. TechnologyService "Systeembesturing"
E60. SystemSoftware "Besturingssysteem"
E61. TechnologyService "Gegevensverzameling en integratie"
E62. SystemSoftware "ETL-component"
E63. ApplicationComponent "Data-laad-en-transformatiecomponent"
E64. SystemSoftware "NoSQL DBMS"
E65. TechnologyService "Dataservices"
E66. TechnologyService "Databaseopslag"
E67. SystemSoftware "Relationeel DBMS"
E68. ApplicationComponent "Gegevensmagazijncomponent"
E69. TechnologyService "Kopie dataopslag"
E70. SystemSoftware "Operational datastore"
E71. SystemSoftware "Datawarehouse"
E72. ApplicationComponent "Data-warehousecomponent"
E73. SystemSoftware "Vulnerability scan-component"
E74. ApplicationComponent "Vulnerability-beheercomponent"
E75. TechnologyService "Kwetsbaarheid detectie"
E76. SystemSoftware "Pentest component"
E77. SystemSoftware "Intrusion Detection component"
E78. ApplicationComponent "IDS-IPS-beheercomponent"
E79. TechnologyService "Inbraakdetectie en preventie"
E80. SystemSoftware "SIEM-component"
E81. ApplicationComponent "SIEM-beheercomponent"
E82. SystemSoftware "Anti-DDOS component"
E83. ApplicationComponent "Anti-DDOS-component"
E84. SystemSoftware "Anti-malware component"
E85. ApplicationComponent "Anti-Malware-component"
E86. TechnologyService "Beveiligingsservices"
E87. TechnologyService "Malware preventie en detectie"
E88. SystemSoftware "Anti-spam component"
E89. ApplicationComponent "Anti-spamcomponent"
E90. TechnologyService "Versleuteling"
E91. SystemSoftware "Sleutelbeheercomponent"
E92. TechnologyService "Dataverlies preventie"
E93. SystemSoftware "Dataverlies preventiecomponent"
E94. ApplicationComponent "Preventie-dataverliescomponent"
E95. TechnologyService "Backup en herstel"
E96. SystemSoftware "Backup- en herstelcomponent"
E97. ApplicationComponent "Data-back-up-en-herstel-component"
E98. TechnologyService "Beheer- en beveiligingsservices"
E99. SystemSoftware "Configuratiebeheercomponent"
E100. TechnologyService "Configuratie"
E101. SystemSoftware "Netwerkbeheercomponent"
E102. ApplicationComponent "Netwerkbeheercomponent"
E103. SystemSoftware "Monitorcomponent"
E104. TechnologyService "Monitoring en signalering"
E105. TechnologyService "Beheerservices"
E106. SystemSoftware "Technische logging component"
E107. ApplicationComponent "Technische logging component"
E108. TechnologyService "Technische archivering"
E109. SystemSoftware "WORM component"
E110. TechnologyService "Mobiele apparaten beheer"
E111. SystemSoftware "Mobile device management component"
E112. ApplicationComponent "Mobile-device-managementcomponent"
E113. TechnologyService "Release-uitvoering"
E114. SystemSoftware "Deploymentcomponent"

Relationships:
R1. Aggregation from E10 to E11
R2. Aggregation from E10 to E21
R3. Aggregation from E10 to E2
R4. Aggregation from E21 to E19
R5. Aggregation from E21 to E22
R6. Realization from E23 to E22
R7. Realization from E20 to E19
R8. Aggregation from E2 to E3
R9. Realization from E1 to E3
R10. Realization from E4 to E3
R11. Aggregation from E11 to E5
R12. Aggregation from E11 to E14
R13. Aggregation from E11 to E9
R14. Aggregation from E11 to E17
R15. Realization from E6 to E5
R16. Realization from E7 to E9
R17. Realization from E12 to E9
R18. Realization from E15 to E14
R19. Realization from E16 to E17
R20. Realization from E18 to E17
R21. Aggregation from E52 to E58
R22. Aggregation from E52 to E27
R23. Aggregation from E52 to E53
R24. Aggregation from E52 to E42
R25. Aggregation from E52 to E65
R26. Aggregation from E42 to E40
R27. Aggregation from E42 to E43
R28. Aggregation from E42 to E46
R29. Realization from E39 to E40
R30. Realization from E41 to E40
R31. Realization from E44 to E43
R32. Realization from E47 to E46
R33. Aggregation from E27 to E35
R34. Aggregation from E27 to E24
R35. Aggregation from E27 to E28
R36. Realization from E26 to E28
R37. Realization from E29 to E28
R38. Realization from E30 to E28
R39. Realization from E25 to E24
R40. Serving from E35 to E34 "Bedient"
R41. Serving from E35 to E33 "Bedient"
R42. Serving from E35 to E32 "Bedient"
R43. Realization from E36 to E35
R44. Realization from E37 to E35
R45. Realization from E38 to E35
R46. Aggregation from E65 to E61
R47. Aggregation from E65 to E69
R48. Aggregation from E65 to E66
R49. Realization from E64 to E66
R50. Realization from E67 to E66
R51. Serving from E69 to E68 "Bedient"
R52. Realization from E70 to E69
R53. Realization from E71 to E69
R54. Realization from E62 to E61
R55. Aggregation from E53 to E54
R56. Aggregation from E53 to E49
R57. Aggregation from E53 to E56
R58. Realization from E48 to E49
R59. Realization from E50 to E49
R60. Realization from E55 to E54
R61. Aggregation from E58 to E59
R62. Realization from E60 to E59
R63. Aggregation from E98 to E105
R64. Aggregation from E98 to E86
R65. Aggregation from E105 to E100
R66. Aggregation from E105 to E108
R67. Aggregation from E105 to E104
R68. Aggregation from E105 to E113
R69. Aggregation from E105 to E95
R70. Aggregation from E105 to E110
R71. Realization from E96 to E95
R72. Realization from E99 to E100
R73. Realization from E101 to E100
R74. Realization from E111 to E110
R75. Realization from E103 to E104
R76. Realization from E106 to E104
R77. Realization from E109 to E108
R78. Realization from E114 to E113
R79. Aggregation from E86 to E79
R80. Aggregation from E86 to E92
R81. Aggregation from E86 to E90
R82. Aggregation from E86 to E87
R83. Aggregation from E86 to E75
R84. Realization from E93 to E92
R85. Realization from E77 to E79
R86. Realization from E80 to E79
R87. Realization from E82 to E79
R88. Realization from E73 to E75
R89. Realization from E76 to E75
R90. Realization from E84 to E87
R91. Realization from E88 to E87
R92. Realization from E91 to E90
R93. Association with isDirected=true from E8 to E7 "was-wordt"
R94. Association with isDirected=true from E13 to E12 "was-wordt"
R95. Association with isDirected=true from E45 to E44 "was-wordt"
R96. Association with isDirected=true from E31 to E30 "was-wordt"
R97. Association with isDirected=true from E72 to E71 "was-wordt"
R98. Association with isDirected=true from E63 to E62 "was-wordt"
R99. Realization from E51 to E49
R100. Association with isDirected=true from E97 to E96 "was-wordt"
R101. Association with isDirected=true from E102 to E101 "was-wordt"
R102. Association with isDirected=true from E112 to E111 "was-wordt"
R103. Association with isDirected=true from E107 to E106 "was-wordt"
R104. Association with isDirected=true from E94 to E93 "was-wordt"
R105. Association with isDirected=true from E78 to E77 "was-wordt"
R106. Association with isDirected=true from E81 to E80 "was-wordt"
R107. Association with isDirected=true from E83 to E82 "was-wordt"
R108. Association with isDirected=true from E74 to E73 "was-wordt"
R109. Association with isDirected=true from E85 to E84 "was-wordt"
R110. Association with isDirected=true from E89 to E88 "was-wordt"
R111. Realization from E57 to E56
