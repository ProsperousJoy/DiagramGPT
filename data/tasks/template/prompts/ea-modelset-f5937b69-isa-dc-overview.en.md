Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 43 elements and 33 relationships.
Title: isa-dc-overview

Elements:
E1. BusinessRole "Data Consumer"
E2. BusinessFunction "User Management"
E3. BusinessFunction "Evidence Management"
E4. BusinessFunction "Evidence Retrieval"
E5. BusinessFunction "Evidence Processing"
E6. BusinessFunction "User Identification" (inside E2)
E7. BusinessFunction "Consent Collection" (inside E2)
E8. BusinessFunction "User Approval" (inside E2)
E9. BusinessFunction "Evidence Identification" (inside E3)
E10. BusinessFunction "Evidence Interpretation" (inside E3)
E11. BusinessFunction "Evidence Provider Discovery" (inside E4)
E12. BusinessFunction "Evidence Requesting" (inside E4)
E13. BusinessInteraction "Identity Exchange"
E14. BusinessInteraction "Competent Authority Information Exchange"
E15. BusinessInteraction "Evidence Request Exchange"
E16. ApplicationComponent "TOOP Connector"
E17. ApplicationComponent "TOOP User Management"
E18. ApplicationFunction "Semantic Mediation" (inside E16)
E19. ApplicationFunction "Data Provider Discovery" (inside E16)
E20. ApplicationFunction "Routing Metadata Discovery" (inside E16)
E21. ApplicationFunction "Evidence Exchange" (inside E16)
E22. ApplicationFunction "User Identification" (inside E17)
E23. ApplicationFunction "User Request Management" (inside E17)
E24. ApplicationComponent "eIDAS eID"
E25. ApplicationComponent "eDelivery"
E26. ApplicationComponent "eDocument"
E27. ApplicationComponent "PePPOL Directory"
E28. ApplicationComponent "eSignature DSI"
E29. ApplicationFunction "Authentication Provision" (inside E24)
E30. ApplicationFunction "Attribute Provision" (inside E24)
E31. ApplicationFunction "Capability Lookup" (inside E25)
E32. ApplicationFunction "Dynamic Service Location" (inside E25)
E33. ApplicationFunction "Message Exchange" (inside E25)
E34. ApplicationFunction "Document Packaging" (inside E26)
E35. ApplicationFunction "Participant Lookup" (inside E27)
E36. ApplicationFunction "Signature Creation" (inside E28)
E37. ApplicationComponent "SMP" (inside E25)
E38. ApplicationComponent "BDXL" (inside E25)
E39. ApplicationComponent "Access Point" (inside E25)
E40. DataObject "Document Container" (inside E26)
E41. ApplicationComponent "eIDAS Node" (inside E24)
E42. ApplicationComponent "Participant Directory" (inside E27)
E43. ApplicationComponent "eSignature" (inside E28)

Relationships:
R1. Realization from E16 to E4
R2. Realization from E16 to E3
R3. Serving from E19 to E11
R4. Serving from E20 to E15
R5. Serving from E21 to E15
R6. Aggregation from E21 to E34
R7. Serving from E18 to E10
R8. Serving from E18 to E9
R9. Realization from E17 to E2
R10. Serving from E22 to E6
R11. Serving from E23 to E7
R12. Serving from E29 to E22
R13. Serving from E30 to E22
R14. Assignment from E41 to E29
R15. Assignment from E41 to E30
R16. Serving from E33 to E21
R17. Serving from E32 to E20
R18. Serving from E31 to E20
R19. Assignment from E37 to E31
R20. Assignment from E38 to E32
R21. Assignment from E39 to E33
R22. Serving from E35 to E19
R23. Assignment from E42 to E35
R24. Access with accessType=Write from E34 to E40
R25. Serving from E36 to E21
R26. Assignment from E43 to E36
R27. Composition from E6 to E13
R28. Composition from E12 to E15
R29. Composition from E11 to E14
R30. Assignment from E1 to E2
R31. Assignment from E1 to E4
R32. Assignment from E1 to E3
R33. Assignment from E1 to E5
