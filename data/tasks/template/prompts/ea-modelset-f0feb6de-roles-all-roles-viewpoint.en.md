Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 90 elements and 143 relationships.
Title: ROLES: All Roles Viewpoint

Elements:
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

Relationships:
R1. Specialization from E26 to E72
R2. Specialization from E26 to E58
R3. Association from E72 to E88
R4. Association from E72 to E89
R5. Specialization from E27 to E58
R6. Specialization from E53 to E58
R7. Association from R6 to E44
R8. Association from E53 to E60
R9. Serving from E53 to E83
R10. Specialization from E29 to E53
R11. Specialization from E29 to E26
R12. Association from R11 to E41
R13. Specialization from E23 to E72
R14. Specialization from E31 to E53
R15. Flow from E31 to E30
R16. Association from R15 to E15
R17. Association from E31 to E88
R18. Specialization from E58 to E72
R19. Association from R18 to E66
R20. Association from E58 to E88
R21. Specialization from E22 to E58
R22. Association from E22 to E36
R23. Specialization from E64 to E72
R24. Association from E64 to E89
R25. Specialization from E28 to E58
R26. Specialization from E28 to E27
R27. Access with accessType=Write from E28 to E1 "Generates"
R28. Specialization from E24 to E58
R29. Specialization from E24 to E39
R30. Association from E2 to E7 "Associated with"
R31. Association from E2 to E11
R32. Association from E2 to E8
R33. Association from E2 to E9
R34. Association from E2 to E1
R35. Association from E2 to R27
R36. Association from E88 to E75
R37. Aggregation from E68 to E26
R38. Aggregation from E68 to E27
R39. Aggregation from E68 to E28
R40. Aggregation from E68 to E24
R41. Aggregation from E68 to E25
R42. Aggregation from E68 to E23
R43. Flow from E25 to E26
R44. Association from R43 to E18
R45. Specialization from E19 to E20
R46. Specialization from E19 to E33
R47. Serving from E19 to E31 "Accrediation"
R48. Specialization from E35 to E33
R49. Serving from E35 to E31 "Issues Auditor Credentials"
R50. Flow from E35 to E19
R51. Association from R50 to E16
R52. Specialization from E20 to E53
R53. Association from R52 to E61
R54. Specialization from E33 to E70
R55. Specialization from E33 to E53
R56. Serving from E59 to E51 "Acts on behalf"
R57. Association from R56 to E52
R58. Specialization from E59 to E53
R59. Specialization from E51 to E53
R60. Serving from E17 to E32 "Depends on"
R61. Association from R60 to E21
R62. Specialization from E17 to E20
R63. Specialization from E32 to E20
R64. Specialization from E43 to E20
R65. Specialization from E43 to E33
R66. Association from E66 to E88
R67. Specialization from E48 to E57
R68. Association from E48 to E49
R69. Specialization from E57 to E33
R70. Association from E49 to E88
R71. Association from E30 to E89
R72. Aggregation from E70 to E72
R73. Association from R72 to E82
R74. Assignment from E7 to E23
R75. Assignment from E10 to E26
R76. Flow from E10 to E11
R77. Association from R76 to E2
R78. Assignment from E11 to E27
R79. Assignment from E11 to E28
R80. Association from R79 to E1
R81. Assignment from E8 to E24
R82. Assignment from E9 to E25
R83. Aggregation from E76 to E67
R84. Aggregation from E76 to E63
R85. Aggregation from E76 to E68
R86. Aggregation from E76 to E78
R87. Association from E76 to E88
R88. Aggregation from E67 to E57
R89. Aggregation from E67 to E47
R90. Aggregation from E67 to E56
R91. Aggregation from E78 to E43
R92. Aggregation from E78 to E62
R93. Aggregation from E63 to E31
R94. Aggregation from E63 to E29
R95. Aggregation from E63 to E37
R96. Aggregation from E63 to E19
R97. Aggregation from E63 to E35
R98. Assignment from E85 to E67
R99. Composition from E85 to E86
R100. Assignment from E85 to E31
R101. Association from R100 to E74
R102. Association from R100 to E75
R103. Specialization from E56 to E72
R104. Specialization from E47 to E53
R105. Association from E50 to E62
R106. Specialization from E12 to E20
R107. Association from E40 to R6
R108. Aggregation from E75 to E55
R109. Association from E75 to E80
R110. Aggregation from E55 to E46
R111. Composition from E55 to E45
R112. Specialization from E55 to E65
R113. Specialization from E4 to E20
R114. Association from E3 to R113
R115. Specialization from E39 to E72
R116. Specialization from E38 to E33
R117. Association from E60 to E50
R118. Association from E60 to E69
R119. Association from E60 to E73
R120. Serving from E73 to E79
R121. Serving from E73 to E77
R122. Serving from E80 to E85 "Governance"
R123. Composition from E80 to E81
R124. Aggregation from E80 to E20
R125. Association from E83 to E75
R126. Association from E87 to E90
R127. Association from E87 to E88
R128. Association from E87 to E74
R129. Association from E87 to E75
R130. Association from E87 to E85
R131. Specialization from E36 to E53
R132. Specialization from E36 to E54
R133. Association from E34 to R22
R134. Specialization from E42 to E53
R135. Assignment from E71 to E70
R136. Specialization from E14 to E22
R137. Specialization from E13 to E22
R138. Specialization from E5 to E13
R139. Specialization from E6 to E13
R140. Serving from E79 to E62
R141. Serving from E79 to E84
R142. Serving from E77 to E62
R143. Specialization from E54 to E53
