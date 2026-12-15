Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 103 elements and 16 relationships.
Title: ESDC SAS - Azure DevOps Boards

Elements:
E1. Label "Diagram Audience: EA Team (SAS, ESA, IA) Diagram Purpose: For discussion purposes only (e.g. does the diagram depict HOW we are working / plan to work?)"
E2. Label "NOT ENDORSED"
E3. Label "Enterprise Architecture Team SAS - Using ADO Boards"
E4. SystemSoftware "Azure DevOps (System Software)"
E5. CourseOfAction "Consider Use of Tags (for Reporting) (Course of Action)"
E6. CourseOfAction "Assign Epics To Managers, Features To Leads (Course of Action)"
E7. Label "GC Principles Relating to ADO Use"
E8. Principle "Capture ADO Items Of Value (Principle)"
E9. Constraint "Capture Only Work Items (Constraint)"
E10. Representation "ADO Epic (Representation)"
E11. BusinessRole "ADO Administration (Business Role)"
E12. Label "v0.1.20210827"
E13. Principle "GC EA Framework"
E14. Principle "Government of Canada Digital Standards"
E15. Grouping "BUSINESS ARCHITECTURE" (inside E13)
E16. Grouping "INFORMATION ARCHITECTURE" (inside E13)
E17. Grouping "SA Services (Grouping)"
E18. Value "Communication Of EA Work (Value)"
E19. Principle "Iterate and Improve Frequently" (inside E14)
E20. Principle "Address Security and Privacy Risks" (inside E14)
E21. Principle "Outcome-Driven Architecture & Strategic Alignment" (inside E15)
E22. Principle "Collect Data to Address Needs" (inside E16)
E23. BusinessService "SA Strategic Planning (Business Service)" (inside E17)
E24. BusinessRole "ADO Operations (Business Role)"
E25. Representation "ADO Feature (Representation)"
E26. Principle "Work In The Open By Default" (inside E14)
E27. Principle "Manage & Reuse Data Strategically, Responsibly" (inside E16)
E28. Principle "Build In Accessibility From the Start" (inside E14)
E29. Value "Knowing WHO is Doing WHAT (Value)" (inside E18)
E30. BusinessCollaboration "Enterprise Architecture Practitioners"
E31. BusinessService "SA Consulting (Business Service)" (inside E17)
E32. BusinessRole "ADO User (Business Role)"
E33. Grouping "APPLICATION ARCHITECTURE" (inside E13)
E34. Principle "Be Good Data Stewards" (inside E14)
E35. Principle "Use & Share Data Openly, Ethically, Securely" (inside E16)
E36. Principle "Empower Staff to Deliver Better Services" (inside E14)
E37. Principle "Use Public Cloud-Hosted SaaS" (inside E33)
E38. Value "Team Contribution Awareness (Value)" (inside E18)
E39. BusinessRole "Enterprise Architect" (inside E30)
E40. BusinessRole "Application Architect" (inside E30)
E41. Representation "ADO User Story (Representation)"
E42. BusinessService "SA Alignment (Business Service)" (inside E17)
E43. Principle "Design With Privacy In Mind" (inside E16)
E44. Principle "Collaborate Widely" (inside E14)
E45. BusinessRole "Information Architect" (inside E30)
E46. BusinessRole "Security Architect" (inside E30)
E47. Product "EA-SAS Team Guide(s) On Use Of ADO (Product)"
E48. Goal "Enable Team Work Management (Goal)"
E49. Grouping "TECHNOLOGY ARCHITECTURE" (inside E13)
E50. Principle "Use Cloud First" (inside E49)
E51. Representation "ADO Task (Representation)"
E52. BusinessCollaboration "Enterprise Architecture Executive Management (Business Collaboration)"
E53. Label "ESDC Principles Relating to ADO Use"
E54. Goal "Improve Team Performance (Goal)"
E55. BusinessRole "EA Manager (Business Role)" (inside E52)
E56. BusinessRole "EA Executive Director (Business Role)" (inside E52)
E57. BusinessRole "ESDC Chief Architect (Business Role)"
E58. Principle "ESDC EA Principles"
E59. BusinessFunction "Team Management (Business Function)"
E60. Gap "[Team] Able To Manage & Track Training Tasks (Gap)"
E61. BusinessFunction "Workload Management (Business Function)" (inside E59)
E62. BusinessFunction "Capacity Management (Business Function)" (inside E59)
E63. Grouping "Security and Privacy Architecture Principles" (inside E58)
E64. Grouping "Enterprise Architecture Principles" (inside E58)
E65. Grouping "Technology Architecture Principles" (inside E58)
E66. Grouping "Business Architecture Principles" (inside E58)
E67. Grouping "Information Architecture Principles" (inside E58)
E68. Grouping "Application Architecture Principles" (inside E58)
E69. Goal "Track All EA Work (SAS, ESA, IA) (Goal)"
E70. BusinessRole "EA Director (Business Role)" (inside E52)
E71. BusinessRole "SABR Director General (Business Role)" (inside E52)
E72. Product "SABR DG Report (Product)"
E73. Principle "Business Continuity" (inside E66)
E74. Principle "Accessible-By-Default" (inside E67)
E75. Principle "Buy What We Can and Build What We Must" (inside E68)
E76. Principle "Security-By-Design" (inside E63)
E77. Principle "Digital First" (inside E64)
E78. Principle "Responsive Change Management" (inside E65)
E79. Goal "Provide Easy Self-Serve Reporting (Goal)"
E80. Gap "[Management] Self-Discover Who Is Doing What (Gap)"
E81. Principle "Mission-Driven" (inside E64)
E82. Principle "Value" (inside E66)
E83. Principle "Common Understanding and Trusted" (inside E67)
E84. BusinessFunction "EA Training Coordination (Business Function)"
E85. Stakeholder "Key Stakeholders (Stakeholder)"
E86. Principle "Privacy-By-Design" (inside E63)
E87. Principle "Quality Level Metrics (QLM) Approach" (inside E65)
E88. Principle "Technology Independence" (inside E68)
E89. Stakeholder "EARB Co-Chair (CIO) (Stakeholder)" (inside E85)
E90. Principle "Reliable" (inside E66)
E91. Principle "Shared Assets" (inside E67)
E92. Principle "Integrity-By-Design" (inside E63)
E93. BusinessProcess "Emergency / Fire Task Creation (Business Process)"
E94. Stakeholder "EARB Co-Chair (Business) (Stakeholder)" (inside E85)
E95. Principle "Service Orientation" (inside E68)
E96. BusinessRole "EA Administrative Assistant (Business Role)"
E97. Principle "Cohesiveness" (inside E66)
E98. BusinessProcess "Sprint Planning (Business Process)"
E99. Principle "Fit-for-Purpose" (inside E67)
E100. Gap "Who Decides What Is A Fire For EA? (Gap)"
E101. Principle "Optimize Services" (inside E66)
E102. BusinessProcess "Backlog Grooming (Business Process)"
E103. Principle "Managed Strategically" (inside E67)

Relationships:
R1. Association from E69 to E52
R2. Association from E69 to E30
R3. Realization from E55 to E54
R4. Serving from E56 to E57
R5. Aggregation from E10 to E25
R6. Aggregation from E25 to E51
R7. Aggregation from E25 to E41
R8. Serving from E47 to E30
R9. Serving from E72 to E71
R10. Association from E48 to E30
R11. Association from E48 to E55
R12. Association from E79 to E52
R13. Assignment from E96 to E84
R14. Association from E60 to E69
R15. Association from E80 to E79
R16. Aggregation from E41 to E51
