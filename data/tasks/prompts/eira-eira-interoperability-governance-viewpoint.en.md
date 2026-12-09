Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 33 elements and 24 relationships.
Title: Interoperability Governance viewpoint

Elements:
E1. Container "Governance content"
E2. Grouping "Legal Governance content"
E3. BusinessProcess "Public Policy Cycle" (inside E2)
E4. Contract "Legal Agreement" (inside E2)
E5. Contract "Legal Interoperability Agreement" (inside E2)
E6. Grouping "Organisational Governance content" (inside E1)
E7. Grouping "Semantic Governance content" (inside E1)
E8. Contract "Semantic Interoperability Agreement" (inside E7)
E9. Contract "Semantic Agreement" (inside E7)
E10. BusinessProcess "Means for Public Policy Objectives Convergence Assurance and Control" (inside E6)
E11. Contract "Specific Agreement" (inside E6)
E12. BusinessObject "Master Data Policy" (inside E7)
E13. Contract "Framework Agreement" (inside E6)
E14. BusinessObject "Open Data Policy" (inside E7)
E15. Contract "Organisational Interoperability Agreement" (inside E6)
E16. Contract "Organisational Agreement" (inside E6)
E17. BusinessObject "Data Portability Policy" (inside E7)
E18. BusinessRole "Data Owner" (inside E6)
E19. BusinessObject "Security Policy" (inside E7)
E20. ValueStream "Delegation of Powers Provisioning Digital Public Services" (inside E6)
E21. BusinessObject "Privacy Policy" (inside E7)
E22. BusinessObject "Data Policy" (inside E7)
E23. Constraint "Interoperable Digital Public Service Implementation Orientation" (inside E6)
E24. Grouping "Technical Governance content" (inside E1)
E25. Contract "Technical Agreement" (inside E24)
E26. WorkPackage "Digitalisation Roadmap" (inside E6)
E27. Contract "Technical Interoperability Agreement" (inside E24)
E28. BusinessObject "Digital Governance" (inside E6)
E29. Goal "Digital Agenda" (inside E6)
E30. BusinessObject "Interoperability Framework" (inside E6)
E31. Goal "Interoperability Strategy" (inside E6)
E32. BusinessObject "Security Framework" (inside E6)
E33. BusinessObject "Privacy Framework" (inside E6)

Relationships:
R1. Specialization from E15 to E16
R2. Association from E16 to E18 "signs or agrees upon"
R3. Association from E28 to E33
R4. Association from E28 to E32
R5. Association from E28 to E16
R6. Association from E28 to E30
R7. Composition from E13 to E16
R8. Specialization from E11 to E13
R9. Association from E10 to E11
R10. Association from E29 to E28
R11. Influence from E29 to E31
R12. Realization from E26 to E29
R13. Realization from E26 to E23
R14. Influence from E20 to E23
R15. Association from E31 to E30
R16. Specialization from E12 to E22
R17. Specialization from E14 to E22
R18. Specialization from E17 to E22
R19. Specialization from E8 to E9
R20. Specialization from E19 to E22
R21. Specialization from E21 to E22
R22. Specialization from E27 to E25
R23. Specialization from E5 to E4
R24. Specialization from E4 to E11
