Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 45 elements and 64 relationships.
Title: SGF: Core Governance Framework Viewpoint

Elements:
E1. BusinessObject "Governance Authority Credential"
E2. BusinessRole "Individual [GDPR: Data Subject]*"
E3. BusinessRole "Trust Anchor"
E4. BusinessRole "(Sovrin) Governance Authority*"
E5. BusinessRole "Organization*"
E6. BusinessRole "Credential Registry"
E7. BusinessRole "Trustee"
E8. BusinessRole "Developer"
E9. Principle "Legal Accountability"
E10. Representation "Purpose"
E11. Representation "Controlled Document"
E12. BusinessRole "Transaction Endorser"
E13. BusinessRole "Founding Steward"
E14. Contract "Sovrin Founding Steward Agreement"
E15. ApplicationComponent "Agent"
E16. BusinessRole "Identity Owner"
E17. Representation "Sovrin Governance Framework Master Document"
E18. BusinessRole "Transaction Author"
E19. BusinessRole "Steward"
E20. BusinessRole "Sovrin Entity"
E21. BusinessObject "Sovereign Domain"
E22. BusinessRole "Agent"
E23. Representation "Natural Person"
E24. BusinessRole "Governance Frameworks Layer Roles"
E25. Representation "Master Document"
E26. DataObject "Sovrin DID"
E27. BusinessRole "Sovrin Ledger Layer Roles"
E28. BusinessRole "Credential Exchange Layer Roles"
E29. ApplicationComponent "Vault"
E30. BusinessRole "Group"
E31. BusinessRole "Entity"
E32. ApplicationComponent "Wallet"
E33. Representation "Sovrin Web of Trust Framework"
E34. Representation "Sovrin Governance Framework (SGF)"
E35. BusinessRole "Sovrin Infrastructure Roles"
E36. BusinessRole "Agent-to-Agent Protocol Layer Roles"
E37. BusinessRole "Sovrin Board of Trustees"
E38. BusinessRole "Sovrin Trustee"
E39. DataObject "Connection"
E40. BusinessActor "Sovrin Community"
E41. BusinessActor "Sovrin Foundation"
E42. BusinessActor "Sovrin Governing Body"
E43. BusinessCollaboration "Sovrin Infrastructure"
E44. CommunicationNetwork "Sovrin Network"
E45. TechnologyCollaboration "Sovrin Ledger"

Relationships:
R1. Association from E31 to E44
R2. Specialization from E16 to E20
R3. Association from R2 to E9
R4. Association from E16 to E21
R5. Serving from E16 to E40
R6. Specialization from E3 to E16
R7. Specialization from E4 to E16
R8. Association from E4 to E44
R9. Specialization from E20 to E31
R10. Association from R9 to E26
R11. Association from E20 to E44
R12. Association from E44 to E34
R13. Specialization from E2 to E16
R14. Association from R13 to E23
R15. Specialization from E5 to E30
R16. Specialization from E5 to E16
R17. Specialization from E8 to E2
R18. Specialization from E8 to E5
R19. Association from E26 to E44
R20. Specialization from E13 to E19
R21. Association from E13 to E14
R22. Specialization from E19 to E5
R23. Association from E14 to E44
R24. Aggregation from E30 to E31
R25. Association from R24 to E39
R26. Aggregation from E35 to E27
R27. Aggregation from E35 to E24
R28. Aggregation from E35 to E28
R29. Aggregation from E35 to E36
R30. Association from E35 to E44
R31. Aggregation from E27 to E19
R32. Aggregation from E27 to E12
R33. Aggregation from E27 to E18
R34. Aggregation from E36 to E8
R35. Aggregation from E36 to E22
R36. Aggregation from E24 to E4
R37. Aggregation from E24 to E3
R38. Aggregation from E24 to E6
R39. Assignment from E41 to E27
R40. Composition from E41 to E42
R41. Assignment from E41 to E4
R42. Association from R41 to E33
R43. Association from R41 to E34
R44. Specialization from E18 to E31
R45. Specialization from E12 to E16
R46. Association from E15 to E22
R47. Aggregation from E34 to E17
R48. Association from E34 to E37
R49. Aggregation from E17 to E11
R50. Composition from E17 to E10
R51. Specialization from E17 to E25
R52. Association from E21 to E15
R53. Association from E21 to E29
R54. Association from E21 to E32
R55. Serving from E37 to E41 "Governance"
R56. Composition from E37 to E38
R57. Aggregation from E37 to E2
R58. Association from E40 to E34
R59. Association from E43 to E45
R60. Association from E43 to E44
R61. Association from E43 to E33
R62. Association from E43 to E34
R63. Association from E43 to E41
R64. Specialization from E7 to E16
