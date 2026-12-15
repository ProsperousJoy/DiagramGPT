Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 81 elements and 18 relationships.
Title: ESDC EA Principles

Elements:
E1. Label "ESDC Architecture Principles"
E2. Label "From v0.18 2019-12-12"
E3. BusinessFunction "Development of EA Principles"
E4. Label "v0.1.2021-10-27"
E5. BusinessRole "Business Architecture"
E6. Principle "ESDC EA Principles"
E7. Grouping "Security and Privacy Architecture Principles" (inside E6)
E8. Grouping "Enterprise Architecture Principles" (inside E6)
E9. Grouping "Technology Architecture Principles" (inside E6)
E10. Grouping "Business Architecture Principles" (inside E6)
E11. Grouping "Information Architecture Principles" (inside E6)
E12. Grouping "Application Architecture Principles" (inside E6)
E13. BusinessActor "Chief Architect"
E14. BusinessRole "Application Architecture"
E15. Principle "Business Continuity" (inside E10)
E16. Principle "Accessible-By-Default" (inside E11)
E17. Principle "Buy What We Can and Build What We Must" (inside E12)
E18. Principle "Enterprise First" (inside E8)
E19. Principle "Security-By-Design" (inside E7)
E20. Principle "Control Technical Diversity" (inside E9)
E21. BusinessRole "Enterprise Architecture"
E22. BusinessRole "Technology Architecture"
E23. Grouping "Architecture Principles Influencers"
E24. Product "Enterprise Mission" (inside E23)
E25. Driver "Current Systems and Technology" (inside E23)
E26. Principle "Client Centric" (inside E8)
E27. Principle "Common Understanding and Trusted" (inside E11)
E28. Principle "Accessibility" (inside E10)
E29. Principle "Privacy-By-Design" (inside E7)
E30. Principle "Responsive Change Management" (inside E9)
E31. Principle "Technology Independence" (inside E12)
E32. BusinessRole "Security Architecture"
E33. CourseOfAction "Enterprise Plans" (inside E23)
E34. Driver "Emerging Industry Trends" (inside E23)
E35. Principle "Digital First" (inside E8)
E36. Principle "Value" (inside E10)
E37. Principle "Shared Assets" (inside E11)
E38. Principle "Integrity-By-Design" (inside E7)
E39. BusinessRole "Data Architecture"
E40. Principle "Service Orientation" (inside E12)
E41. Principle "Quality Level Metrics (QLM) Approach" (inside E9)
E42. CourseOfAction "Enterprise Strategic Initiatives" (inside E23)
E43. Principle "Mission-Driven" (inside E8)
E44. Principle "Reliable" (inside E10)
E45. Principle "Fit-for-Purpose" (inside E11)
E46. WorkPackage "Process Improvement" (inside E42)
E47. BusinessFunction "Quality Management" (inside E42)
E48. Principle "Interoperability" (inside E8)
E49. Value "EA Principles Value"
E50. Principle "Cohesiveness" (inside E10)
E51. Principle "Managed Strategically" (inside E11)
E52. Value "Do The Right Thing" (inside E49)
E53. Constraint "External Constraints" (inside E23)
E54. Value "Do EA Right" (inside E49)
E55. Principle "Optimize Services" (inside E10)
E56. Constraint "Existing Legislation" (inside E53)
E57. Constraint "Potential Legislation" (inside E53)
E58. Constraint "Market Factors" (inside E53)
E59. Constraint "Customer Expectations" (inside E58)
E60. Constraint "Time-To-Market Imperatives" (inside E58)
E61. BusinessProcess "Step 4 - Govern and Communicate EA Principles"
E62. BusinessProcess "Step 2- Definition of the EA Principles"
E63. BusinessRole "Additional Key Stakeholders"
E64. BusinessProcess "Govern Revisions" (inside E61)
E65. BusinessProcess "Agreement of Revisions" (inside E61)
E66. Requirement "Understandable Principles" (inside E62)
E67. Requirement "Consistent Principles" (inside E62)
E68. BusinessProcess "Step 1- Identification of the EA Principles"
E69. BusinessProcess "Step 3 - Revision of EA Principles"
E70. BusinessProcess "Step 5 - Leverage EA Principles"
E71. Requirement "Robust Principles" (inside E62)
E72. BusinessCollaboration "Architecture Review Committee (ARC)"
E73. BusinessCollaboration "Enterprise Architecture Review Board (EARB)"
E74. BusinessProcess "Communicate Revisions" (inside E61)
E75. BusinessProcess "Endorse Revisions" (inside E61)
E76. Requirement "Stable Principles" (inside E62)
E77. Requirement "Complete Principles" (inside E62)
E78. BusinessRole "Senior Management"
E79. BusinessProcess "Champion EA Principles" (inside E61)
E80. BusinessRole "Architecture Practitioner"
E81. BusinessRole "Solution Designer"

Relationships:
R1. Specialization from E21 to E22
R2. Specialization from E21 to E14
R3. Specialization from E21 to E32
R4. Specialization from E21 to E39
R5. Specialization from E21 to E5
R6. Serving from E13 to E21
R7. Influence from E23 to E6
R8. Triggering from E68 to E62
R9. Triggering from E62 to E69
R10. Triggering from E69 to E61
R11. Triggering from E61 to E70
R12. Triggering from E65 to E64
R13. Triggering from E64 to E75
R14. Triggering from E75 to E74
R15. Triggering from E74 to E79
R16. Assignment from E63 to E69
R17. Assignment from E78 to E79
R18. Association from E49 to E6
