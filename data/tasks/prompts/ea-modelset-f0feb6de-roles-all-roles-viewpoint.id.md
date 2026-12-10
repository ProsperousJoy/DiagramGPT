Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 90 elemen dan 143 hubungan.
Judul: ROLES: All Roles Viewpoint

Elemen:
E1. BusinessObject "Zero Knowledge Proof"
E2. BusinessObject "Credential"
E3. Representation "Shared acitivty (website), brand, or product use"
E4. BusinessRole "Persona"
E5. BusinessRole "Active Thing"
E6. BusinessRole "Passive Thing"
E7. BusinessActor "Subject"
E8. BusinessActor "Verifier"
E9. BusinessActor "Insurer"
E10. BusinessActor "Issuer"
E11. BusinessActor "Holder"
E12. BusinessRole "Independent"
E13. BusinessRole "Man-Made Thing"
E14. BusinessRole "Natural Thing"
E15. BusinessObject "Governance Authority Credential"
E16. BusinessObject "Auditor Credential"
E17. BusinessRole "Dependent"
E18. Contract "Insurance"
E19. BusinessRole "Auditor"
E20. BusinessRole "Individual [GDPR: Data Subject]*"
E21. BusinessObject "Guardianship Credential"
E22. BusinessRole "Thing"
E23. BusinessRole "Subject"
E24. BusinessRole "Verifier"
E25. BusinessRole "Insurer"
E26. BusinessRole "Issuer"
E27. BusinessRole "Holder"
E28. BusinessRole "Prover"
E29. BusinessRole "Trust Anchor"
E30. BusinessRole "Other Governance Authority"
E31. BusinessRole "(Sovrin) Governance Authority*"
E32. BusinessRole "Guardian"
E33. BusinessRole "Organization*"
E34. BusinessObject "Thing Controller Credential"
E35. BusinessRole "Auditor Accreditor"
E36. BusinessRole "Thing Controller"
E37. BusinessRole "Credential Registry"
E38. BusinessRole "Social Purpose Organization"
E39. BusinessRole "Relying Party"
E40. Representation "Legal Identity"
E41. BusinessObject "Trust Anchor Credential"
E42. BusinessRole "Trustee"
E43. BusinessRole "Developer"
E44. Principle "Legal Accountability"
E45. Representation "Purpose"
E46. Representation "Controlled Document"
E47. BusinessRole "Transaction Endorser"
E48. BusinessRole "Founding Steward"
E49. Contract "Sovrin Founding Steward Agreement"
E50. ApplicationComponent "Agent"
E51. BusinessRole "Delegator"
E52. BusinessObject "Delegation Credential"
E53. BusinessRole "Identity Owner"
E54. BusinessRole "Controller"
E55. Representation "Sovrin Governance Framework Master Document"
E56. BusinessRole "Transaction Author"
E57. BusinessRole "Steward"
E58. BusinessRole "Sovrin Entity"
E59. BusinessRole "Delegate"
E60. BusinessObject "Sovereign Domain"
E61. Representation "Natural Person"
E62. BusinessRole "Agent"
E63. BusinessRole "Governance Frameworks Layer Roles"
E64. BusinessRole "Other Entity"
E65. Representation "Master Document"
E66. DataObject "Sovrin DID"
E67. BusinessRole "Sovrin Ledger Layer Roles"
E68. BusinessRole "Credential Exchange Layer Roles"
E69. ApplicationComponent "Vault"
E70. BusinessRole "Group"
E71. BusinessActor "Group"
E72. BusinessRole "Entity"
E73. ApplicationComponent "Wallet"
E74. Representation "Sovrin Web of Trust Framework"
E75. Representation "Sovrin Governance Framework (SGF)"
E76. BusinessRole "Sovrin Infrastructure Roles"
E77. ApplicationComponent "Edge Agent"
E78. BusinessRole "Agent-to-Agent Protocol Layer Roles"
E79. ApplicationComponent "Cloud Agent"
E80. BusinessRole "Sovrin Board of Trustees"
E81. BusinessRole "Sovrin Trustee"
E82. DataObject "Connection"
E83. BusinessActor "Sovrin Community"
E84. ApplicationService "(Cloud Agent) Service Endpoint"
E85. BusinessActor "Sovrin Foundation"
E86. BusinessActor "Sovrin Governing Body"
E87. BusinessCollaboration "Sovrin Infrastructure"
E88. CommunicationNetwork "Sovrin Network"
E89. CommunicationNetwork "Another Network (other than Sovrin)"
E90. TechnologyCollaboration "Sovrin Ledger"

Hubungan:
R1. Specialization dari E26 ke E72
R2. Specialization dari E26 ke E58
R3. Association dari E72 ke E88
R4. Association dari E72 ke E89
R5. Specialization dari E27 ke E58
R6. Specialization dari E53 ke E58
R7. Association dari R6 ke E44
R8. Association dari E53 ke E60
R9. Serving dari E53 ke E83
R10. Specialization dari E29 ke E53
R11. Specialization dari E29 ke E26
R12. Association dari R11 ke E41
R13. Specialization dari E23 ke E72
R14. Specialization dari E31 ke E53
R15. Flow dari E31 ke E30
R16. Association dari R15 ke E15
R17. Association dari E31 ke E88
R18. Specialization dari E58 ke E72
R19. Association dari R18 ke E66
R20. Association dari E58 ke E88
R21. Specialization dari E22 ke E58
R22. Association dari E22 ke E36
R23. Specialization dari E64 ke E72
R24. Association dari E64 ke E89
R25. Specialization dari E28 ke E58
R26. Specialization dari E28 ke E27
R27. Access dengan accessType=Write dari E28 ke E1 "Generates"
R28. Specialization dari E24 ke E58
R29. Specialization dari E24 ke E39
R30. Association dari E2 ke E7 "Associated with"
R31. Association dari E2 ke E11
R32. Association dari E2 ke E8
R33. Association dari E2 ke E9
R34. Association dari E2 ke E1
R35. Association dari E2 ke R27
R36. Association dari E88 ke E75
R37. Aggregation dari E68 ke E26
R38. Aggregation dari E68 ke E27
R39. Aggregation dari E68 ke E28
R40. Aggregation dari E68 ke E24
R41. Aggregation dari E68 ke E25
R42. Aggregation dari E68 ke E23
R43. Flow dari E25 ke E26
R44. Association dari R43 ke E18
R45. Specialization dari E19 ke E20
R46. Specialization dari E19 ke E33
R47. Serving dari E19 ke E31 "Accrediation"
R48. Specialization dari E35 ke E33
R49. Serving dari E35 ke E31 "Issues Auditor Credentials"
R50. Flow dari E35 ke E19
R51. Association dari R50 ke E16
R52. Specialization dari E20 ke E53
R53. Association dari R52 ke E61
R54. Specialization dari E33 ke E70
R55. Specialization dari E33 ke E53
R56. Serving dari E59 ke E51 "Acts on behalf"
R57. Association dari R56 ke E52
R58. Specialization dari E59 ke E53
R59. Specialization dari E51 ke E53
R60. Serving dari E17 ke E32 "Depends on"
R61. Association dari R60 ke E21
R62. Specialization dari E17 ke E20
R63. Specialization dari E32 ke E20
R64. Specialization dari E43 ke E20
R65. Specialization dari E43 ke E33
R66. Association dari E66 ke E88
R67. Specialization dari E48 ke E57
R68. Association dari E48 ke E49
R69. Specialization dari E57 ke E33
R70. Association dari E49 ke E88
R71. Association dari E30 ke E89
R72. Aggregation dari E70 ke E72
R73. Association dari R72 ke E82
R74. Assignment dari E7 ke E23
R75. Assignment dari E10 ke E26
R76. Flow dari E10 ke E11
R77. Association dari R76 ke E2
R78. Assignment dari E11 ke E27
R79. Assignment dari E11 ke E28
R80. Association dari R79 ke E1
R81. Assignment dari E8 ke E24
R82. Assignment dari E9 ke E25
R83. Aggregation dari E76 ke E67
R84. Aggregation dari E76 ke E63
R85. Aggregation dari E76 ke E68
R86. Aggregation dari E76 ke E78
R87. Association dari E76 ke E88
R88. Aggregation dari E67 ke E57
R89. Aggregation dari E67 ke E47
R90. Aggregation dari E67 ke E56
R91. Aggregation dari E78 ke E43
R92. Aggregation dari E78 ke E62
R93. Aggregation dari E63 ke E31
R94. Aggregation dari E63 ke E29
R95. Aggregation dari E63 ke E37
R96. Aggregation dari E63 ke E19
R97. Aggregation dari E63 ke E35
R98. Assignment dari E85 ke E67
R99. Composition dari E85 ke E86
R100. Assignment dari E85 ke E31
R101. Association dari R100 ke E74
R102. Association dari R100 ke E75
R103. Specialization dari E56 ke E72
R104. Specialization dari E47 ke E53
R105. Association dari E50 ke E62
R106. Specialization dari E12 ke E20
R107. Association dari E40 ke R6
R108. Aggregation dari E75 ke E55
R109. Association dari E75 ke E80
R110. Aggregation dari E55 ke E46
R111. Composition dari E55 ke E45
R112. Specialization dari E55 ke E65
R113. Specialization dari E4 ke E20
R114. Association dari E3 ke R113
R115. Specialization dari E39 ke E72
R116. Specialization dari E38 ke E33
R117. Association dari E60 ke E50
R118. Association dari E60 ke E69
R119. Association dari E60 ke E73
R120. Serving dari E73 ke E79
R121. Serving dari E73 ke E77
R122. Serving dari E80 ke E85 "Governance"
R123. Composition dari E80 ke E81
R124. Aggregation dari E80 ke E20
R125. Association dari E83 ke E75
R126. Association dari E87 ke E90
R127. Association dari E87 ke E88
R128. Association dari E87 ke E74
R129. Association dari E87 ke E75
R130. Association dari E87 ke E85
R131. Specialization dari E36 ke E53
R132. Specialization dari E36 ke E54
R133. Association dari E34 ke R22
R134. Specialization dari E42 ke E53
R135. Assignment dari E71 ke E70
R136. Specialization dari E14 ke E22
R137. Specialization dari E13 ke E22
R138. Specialization dari E5 ke E13
R139. Specialization dari E6 ke E13
R140. Serving dari E79 ke E62
R141. Serving dari E79 ke E84
R142. Serving dari E77 ke E62
R143. Specialization dari E54 ke E53
