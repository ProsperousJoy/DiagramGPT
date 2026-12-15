Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 37 elements and 55 relationships.
Title: ROLES: Core Functional Roles Viewpoint

Elements:
E1. BusinessActor "Subject"
E2. BusinessActor "Verifier"
E3. BusinessActor "Insurer"
E4. BusinessActor "Issuer"
E5. BusinessActor "Holder"
E6. BusinessObject "Governance Authority Credential"
E7. Contract "Insurance"
E8. BusinessRole "Thing"
E9. BusinessRole "Subject"
E10. BusinessRole "Verifier"
E11. BusinessRole "Insurer"
E12. BusinessRole "Issuer"
E13. BusinessRole "Holder"
E14. BusinessRole "Prover"
E15. BusinessRole "Trust Anchor"
E16. BusinessRole "Other Governance Authority"
E17. BusinessRole "(Sovrin) Governance Authority*"
E18. BusinessObject "Thing Controller Credential"
E19. BusinessRole "Thing Controller"
E20. BusinessRole "Credential Registry"
E21. BusinessRole "Relying Party"
E22. Representation "Legal Identity"
E23. BusinessObject "Trust Anchor Credential"
E24. Principle "Legal Accountability"
E25. Contract "Sovrin Founding Steward Agreement"
E26. BusinessRole "Identity Owner"
E27. BusinessRole "Sovrin Entity"
E28. BusinessRole "Governance Frameworks Layer Roles"
E29. BusinessRole "Other Entity"
E30. DataObject "Sovrin DID"
E31. BusinessRole "Credential Exchange Layer Roles"
E32. BusinessRole "Entity"
E33. BusinessRole "Sovrin Infrastructure Roles"
E34. DataObject "Connection"
E35. BusinessActor "Sovrin Community"
E36. CommunicationNetwork "Sovrin Network"
E37. CommunicationNetwork "Another Network (other than Sovrin)"

Relationships:
R1. Specialization from E12 to E32
R2. Specialization from E12 to E27
R3. Association from E32 to E36
R4. Association from E32 to E37
R5. Specialization from E13 to E27
R6. Specialization from E26 to E27
R7. Association from R6 to E24
R8. Serving from E26 to E35
R9. Specialization from E15 to E26
R10. Specialization from E15 to E12
R11. Association from R10 to E23
R12. Specialization from E9 to E32
R13. Specialization from E17 to E26
R14. Flow from E17 to E16
R15. Association from R14 to E6
R16. Association from E17 to E36
R17. Specialization from E27 to E32
R18. Association from R17 to E30
R19. Association from E27 to E36
R20. Specialization from E8 to E27
R21. Association from E8 to E19
R22. Specialization from E29 to E32
R23. Association from E29 to E37
R24. Specialization from E14 to E27
R25. Specialization from E14 to E13
R26. Specialization from E10 to E27
R27. Specialization from E10 to E21
R28. Aggregation from E31 to E12
R29. Aggregation from E31 to E13
R30. Aggregation from E31 to E14
R31. Aggregation from E31 to E10
R32. Aggregation from E31 to E11
R33. Aggregation from E31 to E9
R34. Flow from E11 to E12
R35. Association from R34 to E7
R36. Association from E30 to E36
R37. Association from E25 to E36
R38. Association from E16 to E37
R39. Assignment from E1 to E9
R40. Assignment from E4 to E12
R41. Flow from E4 to E5
R42. Assignment from E5 to E13
R43. Assignment from E5 to E14
R44. Assignment from E2 to E10
R45. Assignment from E3 to E11
R46. Aggregation from E33 to E28
R47. Aggregation from E33 to E31
R48. Association from E33 to E36
R49. Aggregation from E28 to E17
R50. Aggregation from E28 to E15
R51. Aggregation from E28 to E20
R52. Association from E22 to R6
R53. Specialization from E21 to E32
R54. Specialization from E19 to E26
R55. Association from E18 to R21
