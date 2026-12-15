Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 114 elemen dan 111 hubungan.
Judul: Technologiecomponenten en -services mapping

Elemen:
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

Hubungan:
R1. Aggregation dari E10 ke E11
R2. Aggregation dari E10 ke E21
R3. Aggregation dari E10 ke E2
R4. Aggregation dari E21 ke E19
R5. Aggregation dari E21 ke E22
R6. Realization dari E23 ke E22
R7. Realization dari E20 ke E19
R8. Aggregation dari E2 ke E3
R9. Realization dari E1 ke E3
R10. Realization dari E4 ke E3
R11. Aggregation dari E11 ke E5
R12. Aggregation dari E11 ke E14
R13. Aggregation dari E11 ke E9
R14. Aggregation dari E11 ke E17
R15. Realization dari E6 ke E5
R16. Realization dari E7 ke E9
R17. Realization dari E12 ke E9
R18. Realization dari E15 ke E14
R19. Realization dari E16 ke E17
R20. Realization dari E18 ke E17
R21. Aggregation dari E52 ke E58
R22. Aggregation dari E52 ke E27
R23. Aggregation dari E52 ke E53
R24. Aggregation dari E52 ke E42
R25. Aggregation dari E52 ke E65
R26. Aggregation dari E42 ke E40
R27. Aggregation dari E42 ke E43
R28. Aggregation dari E42 ke E46
R29. Realization dari E39 ke E40
R30. Realization dari E41 ke E40
R31. Realization dari E44 ke E43
R32. Realization dari E47 ke E46
R33. Aggregation dari E27 ke E35
R34. Aggregation dari E27 ke E24
R35. Aggregation dari E27 ke E28
R36. Realization dari E26 ke E28
R37. Realization dari E29 ke E28
R38. Realization dari E30 ke E28
R39. Realization dari E25 ke E24
R40. Serving dari E35 ke E34 "Bedient"
R41. Serving dari E35 ke E33 "Bedient"
R42. Serving dari E35 ke E32 "Bedient"
R43. Realization dari E36 ke E35
R44. Realization dari E37 ke E35
R45. Realization dari E38 ke E35
R46. Aggregation dari E65 ke E61
R47. Aggregation dari E65 ke E69
R48. Aggregation dari E65 ke E66
R49. Realization dari E64 ke E66
R50. Realization dari E67 ke E66
R51. Serving dari E69 ke E68 "Bedient"
R52. Realization dari E70 ke E69
R53. Realization dari E71 ke E69
R54. Realization dari E62 ke E61
R55. Aggregation dari E53 ke E54
R56. Aggregation dari E53 ke E49
R57. Aggregation dari E53 ke E56
R58. Realization dari E48 ke E49
R59. Realization dari E50 ke E49
R60. Realization dari E55 ke E54
R61. Aggregation dari E58 ke E59
R62. Realization dari E60 ke E59
R63. Aggregation dari E98 ke E105
R64. Aggregation dari E98 ke E86
R65. Aggregation dari E105 ke E100
R66. Aggregation dari E105 ke E108
R67. Aggregation dari E105 ke E104
R68. Aggregation dari E105 ke E113
R69. Aggregation dari E105 ke E95
R70. Aggregation dari E105 ke E110
R71. Realization dari E96 ke E95
R72. Realization dari E99 ke E100
R73. Realization dari E101 ke E100
R74. Realization dari E111 ke E110
R75. Realization dari E103 ke E104
R76. Realization dari E106 ke E104
R77. Realization dari E109 ke E108
R78. Realization dari E114 ke E113
R79. Aggregation dari E86 ke E79
R80. Aggregation dari E86 ke E92
R81. Aggregation dari E86 ke E90
R82. Aggregation dari E86 ke E87
R83. Aggregation dari E86 ke E75
R84. Realization dari E93 ke E92
R85. Realization dari E77 ke E79
R86. Realization dari E80 ke E79
R87. Realization dari E82 ke E79
R88. Realization dari E73 ke E75
R89. Realization dari E76 ke E75
R90. Realization dari E84 ke E87
R91. Realization dari E88 ke E87
R92. Realization dari E91 ke E90
R93. Association dengan isDirected=true dari E8 ke E7 "was-wordt"
R94. Association dengan isDirected=true dari E13 ke E12 "was-wordt"
R95. Association dengan isDirected=true dari E45 ke E44 "was-wordt"
R96. Association dengan isDirected=true dari E31 ke E30 "was-wordt"
R97. Association dengan isDirected=true dari E72 ke E71 "was-wordt"
R98. Association dengan isDirected=true dari E63 ke E62 "was-wordt"
R99. Realization dari E51 ke E49
R100. Association dengan isDirected=true dari E97 ke E96 "was-wordt"
R101. Association dengan isDirected=true dari E102 ke E101 "was-wordt"
R102. Association dengan isDirected=true dari E112 ke E111 "was-wordt"
R103. Association dengan isDirected=true dari E107 ke E106 "was-wordt"
R104. Association dengan isDirected=true dari E94 ke E93 "was-wordt"
R105. Association dengan isDirected=true dari E78 ke E77 "was-wordt"
R106. Association dengan isDirected=true dari E81 ke E80 "was-wordt"
R107. Association dengan isDirected=true dari E83 ke E82 "was-wordt"
R108. Association dengan isDirected=true dari E74 ke E73 "was-wordt"
R109. Association dengan isDirected=true dari E85 ke E84 "was-wordt"
R110. Association dengan isDirected=true dari E89 ke E88 "was-wordt"
R111. Realization dari E57 ke E56
