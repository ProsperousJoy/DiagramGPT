Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 161 elements and 100 relationships.
Title: Technical view - application

Elements:
E1. Container "Organisational Functional content"
E2. Contract "Specific Agreement" (inside E1)
E3. BusinessRole "Digital Public Service Delivery Consumer" (inside E1)
E4. BusinessRole "Digital Public Service Delivery Provider" (inside E1)
E5. BusinessInterface "Digital Public Service Delivery" (inside E1)
E6. BusinessService "Digital Public Service" (inside E1)
E7. Capability "Digital Business Capability" (inside E1)
E8. Grouping "Technical Application Functional content"
E9. ApplicationComponent "Interoperable Digital Solution" (inside E8)
E10. Grouping "Application Presentation and Access Enablers" (inside E9)
E11. Grouping "Outsourcing Strategy Solution"
E12. ApplicationInterface "Machine to Machine Interface" (inside E10)
E13. ApplicationInterface "Human Interface" (inside E10)
E14. TechnologyService "Saas" (inside E11)
E15. TechnologyService "PaaS" (inside E14)
E16. TechnologyService "IaaS" (inside E15)
E17. ApplicationService "Digital Solution Service" (inside E9)
E18. Container "Semantic view"
E19. DataObject "Shared Knowledge Base" (inside E18)
E20. ApplicationComponent "Digital Solution Component" (inside E9)
E21. Container "Technology InfrastructureFunctional Content"
E22. TechnologyService "Computing Hosting, Networking, and Data Hosting Infrastructure" (inside E21)
E23. ApplicationComponent "Shared Platform" (inside E8)
E24. Grouping "Discovery Enablers" (inside E23)
E25. Grouping "Orchestration Enablers" (inside E23)
E26. Grouping "Security Enablers" (inside E23)
E27. Grouping "Test Enablers" (inside E23)
E28. ApplicationService "Conformance Testing Service" (inside E27)
E29. DataObject "API Catalogue" (inside E24)
E30. ApplicationService "API Discovery and Catalogue Service" (inside E24)
E31. ApplicationInterface "API" (inside E24)
E32. DataObject "Software Components Catalogue" (inside E24)
E33. ApplicationService "Orchestration Service" (inside E25)
E34. ApplicationService "Firewall Service" (inside E26)
E35. DataObject "Service Registry" (inside E24)
E36. ApplicationService "Service Discovery and Registry Service" (inside E24)
E37. ApplicationService "Software Component Discovery and Catalogue Service" (inside E24)
E38. ApplicationService "Audit Service" (inside E26)
E39. Grouping "Technical Governance content"
E40. Contract "Technical Agreement" (inside E39)
E41. Container "Legal view"
E42. ApplicationComponent "Conformance Testing Component" (inside E27)
E43. BusinessObject "Shared Legal Framework" (inside E41)
E44. ApplicationComponent "Firewall Component" (inside E26)
E45. ApplicationComponent "API Catalogue Component" (inside E24)
E46. ApplicationInterface "Web Service" (inside E24)
E47. ApplicationComponent "Software Component Catalogue Component" (inside E24)
E48. ApplicationComponent "Service Registry Component" (inside E24)
E49. ApplicationComponent "Audit Component" (inside E26)
E50. ApplicationComponent "Orchestration Component" (inside E25)
E51. BusinessObject "Conformance Test Scenario" (inside E27)
E52. Contract "Technical Interoperability Agreement" (inside E39)
E53. Grouping "Trust Enablers" (inside E23)
E54. Grouping "Identification and Access Enablers" (inside E23)
E55. Grouping "Data Exchange Enablers" (inside E23)
E56. ApplicationService "e-Signature Creation Service" (inside E53)
E57. ApplicationService "e-Seal Creation Service" (inside E53)
E58. ApplicationService "e-Timestamp Creation Service" (inside E53)
E59. ApplicationService "Integrity Verification Service" (inside E53)
E60. ApplicationService "Blockchain Service" (inside E53)
E61. ApplicationService "Data Exchange Service" (inside E55)
E62. ApplicationService "Authentication Service" (inside E54)
E63. ApplicationService "Request Validation Service" (inside E54)
E64. ApplicationService "Registration Service" (inside E54)
E65. DataObject "Directory" (inside E54)
E66. ApplicationService "Identity management Service" (inside E54)
E67. ApplicationService "Access Management Service" (inside E54)
E68. Principle "Architecture Principle"
E69. ApplicationService "Authorisation Service" (inside E54)
E70. ApplicationService "e-Signature Verification and Validation Service" (inside E53)
E71. ApplicationService "e-Seal Verification and Validation Service" (inside E53)
E72. ApplicationService "e-Timestamp Verification and Validation Service" (inside E53)
E73. ApplicationComponent "Blockchain Component" (inside E53)
E74. Requirement "Detail-Level Architecture Requirement"
E75. ApplicationComponent "Data Exchange Component" (inside E55)
E76. ApplicationComponent "Identification Component" (inside E54)
E77. ApplicationComponent "Access Management Component" (inside E54)
E78. ApplicationService "Accounting Service" (inside E54)
E79. ApplicationService "e-Signature Preservation Service" (inside E53)
E80. ApplicationService "e-Seal Preservation Service" (inside E53)
E81. ApplicationService "Registered Electronic Delivery Service" (inside E53)
E82. DataObject "Solution Specification"
E83. ApplicationComponent "Trust Service Provisioning Component" (inside E53)
E84. Grouping "Data Management Enablers" (inside E23)
E85. Grouping "Privacy Enablers" (inside E23)
E86. ApplicationService "Data Syntax Mapping Catalogue Service" (inside E84)
E87. ApplicationService "Privacy Service" (inside E85)
E88. ApplicationService "Ontological Class Mapping Catalogue Service" (inside E84)
E89. DataObject "Ontological Class Mapping Catalogue" (inside E84)
E90. ApplicationService "Metadata Management Service" (inside E84)
E91. ApplicationService "e-Archiving Service" (inside E84)
E92. ApplicationService "Data Management Service" (inside E84)
E93. ApplicationService "Content Management Service" (inside E84)
E94. ApplicationService "Forms Management Service" (inside E84)
E95. ApplicationService "Data Publication Service" (inside E84)
E96. ApplicationService "Data Extraction, Transformation, and Loading Service" (inside E84)
E97. ApplicationService "Data Quality Service" (inside E84)
E98. ApplicationComponent "Privacy Component" (inside E85)
E99. ApplicationComponent "Ontological Class Mapping Catalogue Component" (inside E84)
E100. ApplicationComponent "Metadata Management Component" (inside E84)
E101. ApplicationComponent "e-Archiving Component" (inside E84)
E102. ApplicationComponent "Forms Management Component" (inside E84)
E103. ApplicationComponent "Data Publication Component" (inside E84)
E104. ApplicationComponent "Data Management Component" (inside E84)
E105. ApplicationComponent "Data Extraction, Transformation, and Loading Component" (inside E84)
E106. ApplicationComponent "Data Quality Component" (inside E84)
E107. DataObject "Data Syntax Mapping Catalogue" (inside E84)
E108. ApplicationComponent "Data Syntax Mapping Catalogue Component" (inside E84)
E109. Grouping "Knowledge Discovery Enablers" (inside E23)
E110. Grouping "Analytics Enablers" (inside E23)
E111. Grouping "Translation Enablers" (inside E23)
E112. Grouping "User Experience Management Enablers" (inside E23)
E113. Grouping "Digital Workplace Enablers" (inside E23)
E114. ApplicationService "Knowledge Discovery Component Service" (inside E109)
E115. DataObject "Knowledge Triplestore" (inside E109)
E116. ApplicationService "Data Analytics Service" (inside E110)
E117. ApplicationService "Artificial Intelligence Service" (inside E110)
E118. ApplicationService "Machine Translation Service" (inside E111)
E119. ApplicationService "UX Management Service" (inside E112)
E120. ApplicationService "Digital Workplace Service" (inside E113)
E121. ApplicationService "MyInfo Service" (inside E119)
E122. ApplicationService "MyCalendar Service" (inside E119)
E123. ApplicationService "MySingleWindow Service" (inside E119)
E124. ApplicationService "MyDigitalPublicServicesDeliveryPreferences Service" (inside E119)
E125. ApplicationComponent "Knowledge Discovery Component" (inside E109)
E126. ApplicationComponent "Data Analytics Component" (inside E110)
E127. ApplicationComponent "Artificial Intelligence Component" (inside E110)
E128. ApplicationComponent "Machine Translation Component" (inside E111)
E129. ApplicationComponent "UX Management Component" (inside E112)
E130. ApplicationComponent "Digital Workplace Component" (inside E113)
E131. ApplicationComponent "MyInfo Component" (inside E129)
E132. ApplicationComponent "MyCalendar Component" (inside E129)
E133. ApplicationComponent "MySingleWindow Component" (inside E129)
E134. ApplicationComponent "MyDigitalPublicServicesDeliveryPreferences Component" (inside E129)
E135. Grouping "Financial Transaction Enablers" (inside E23)
E136. Grouping "Public Procurement Enablers" (inside E23)
E137. Grouping "eProcurement Enablers" (inside E23)
E138. ApplicationService "e-Payment Service" (inside E135)
E139. ApplicationService "eProcurement Invoicing Service" (inside E137)
E140. ApplicationService "eProcurement Accessing Service" (inside E136)
E141. ApplicationService "eProcurement Contracting Service" (inside E136)
E142. ApplicationService "eProcurement Evaluating Service" (inside E136)
E143. ApplicationService "eProcurement Notifying Service" (inside E136)
E144. ApplicationService "eProcurement Quoting Service" (inside E136)
E145. ApplicationComponent "e-Payment Component" (inside E135)
E146. ApplicationComponent "eProcurement Invoicing Component" (inside E137)
E147. ApplicationComponent "eProcurement Accessing Component" (inside E136)
E148. ApplicationComponent "eProcurement Contracting Component" (inside E136)
E149. ApplicationComponent "eProcurement Evaluating Component" (inside E136)
E150. ApplicationComponent "eProcurement Notifying Component" (inside E136)
E151. ApplicationComponent "eProcurement Quoting Component" (inside E136)
E152. ApplicationService "eProcurement Awarding Service" (inside E136)
E153. ApplicationService "eProcurement Discovering Service" (inside E136)
E154. ApplicationService "eProcurement Fulfilling Service" (inside E136)
E155. ApplicationService "eProcurement Ordering Service" (inside E136)
E156. ApplicationService "eProcurement Submitting Service" (inside E136)
E157. ApplicationComponent "eProcurement Awarding Component" (inside E136)
E158. ApplicationComponent "eProcurement Discovering Component" (inside E136)
E159. ApplicationComponent "eProcurement Fulfilling Component" (inside E136)
E160. ApplicationComponent "eProcurement Ordering Component" (inside E136)
E161. ApplicationComponent "eProcurement Submitting Component" (inside E136)

Relationships:
R1. Realization from E6 to E7
R2. Aggregation from E6 to E6
R3. Association from E4 to E40
R4. Association from E3 to E40
R5. Composition from E2 to E40
R6. Assignment from E5 to E6
R7. Influence from E39 to E8
R8. Specialization from E52 to E40
R9. Influence from E43 to E39
R10. Influence from E43 to E8
R11. Aggregation from E9 to E9
R12. Composition from E9 to E23
R13. Realization from E20 to E17
R14. Access with accessType=Write from E17 to E19
R15. Assignment from E13 to E17
R16. Realization from E13 to E5
R17. Assignment from E12 to E17
R18. Realization from E12 to E5
R19. Realization from E48 to E36
R20. Association from E30 to E29
R21. Realization from E45 to E30
R22. Specialization from E46 to E31
R23. Association from E31 to E29
R24. Realization from E31 to E10
R25. Association from E35 to E46 "is a"
R26. Association from E35 to E36
R27. Association from E37 to E32
R28. Realization from E47 to E37
R29. Realization from E50 to E33
R30. Realization from E49 to E38
R31. Realization from E44 to E34
R32. Realization from E42 to E28
R33. Access with accessType=Write from E42 to E51
R34. Realization from E83 to E79
R35. Realization from E83 to E71
R36. Realization from E83 to E58
R37. Realization from E83 to E80
R38. Realization from E83 to E56
R39. Realization from E83 to E57
R40. Realization from E83 to E72
R41. Realization from E83 to E81
R42. Realization from E83 to E70
R43. Realization from E83 to E59
R44. Realization from E73 to E60
R45. Access with accessType=Write from E62 to E65
R46. Access with accessType=Write from E64 to E65
R47. Realization from E76 to E62
R48. Realization from E76 to E64
R49. Realization from E76 to E63
R50. Access with accessType=Write from E67 to E65
R51. Specialization from E67 to E69
R52. Specialization from E67 to E78
R53. Specialization from E67 to E66
R54. Realization from E77 to E67
R55. Access with accessType=Write from E63 to E65
R56. Realization from E75 to E61
R57. Realization from E103 to E95
R58. Realization from E102 to E93
R59. Realization from E102 to E94
R60. Realization from E104 to E92
R61. Realization from E101 to E91
R62. Realization from E100 to E90
R63. Realization from E106 to E97
R64. Realization from E105 to E96
R65. Association from E88 to E89
R66. Realization from E99 to E88
R67. Association from E86 to E107
R68. Realization from E108 to E86
R69. Realization from E98 to E87
R70. Association from E114 to E115
R71. Realization from E125 to E114
R72. Realization from E126 to E116
R73. Realization from E127 to E117
R74. Realization from E128 to E118
R75. Realization from E129 to E119
R76. Realization from E131 to E121
R77. Realization from E132 to E122
R78. Realization from E133 to E123
R79. Realization from E134 to E124
R80. Realization from E130 to E120
R81. Realization from E147 to E140
R82. Realization from E157 to E152
R83. Realization from E148 to E141
R84. Realization from E158 to E153
R85. Realization from E149 to E142
R86. Realization from E159 to E154
R87. Realization from E150 to E143
R88. Realization from E160 to E155
R89. Realization from E151 to E144
R90. Realization from E161 to E156
R91. Realization from E145 to E138
R92. Realization from E146 to E139
R93. Influence from E68 to E8
R94. Influence from E68 to E39
R95. Influence from E68 to E74
R96. Association from E74 to E8 "Adds granularity"
R97. Association from E74 to E39 "Adds granularity"
R98. Realization from E82 to E74
R99. Realization from E14 to E17
R100. Serving from E22 to E20
