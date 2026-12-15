Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 80 elements and 18 relationships.
Title: ESDC EA Principles

Elements:
E1. Label "ESDC Enterprise Architecture Principles"
E2. Label "From v0.18 2019-12-12"
E3. BusinessFunction "Development of EA Principles"
E4. BusinessRole "Business Architecture"
E5. Principle "ESDC EA Principles"
E6. BusinessActor "Chief Architect"
E7. Grouping "Security and Privacy Architecture Principles" (inside E5)
E8. Grouping "Enterprise Architecture Principles" (inside E5)
E9. Grouping "Technology Architecture Principles" (inside E5)
E10. Grouping "Business Architecture Principles" (inside E5)
E11. Grouping "Information Architecture Principles" (inside E5)
E12. Grouping "Application Architecture Principles" (inside E5)
E13. BusinessRole "Application Architecture"
E14. Grouping "Architecture Principles Influencers"
E15. Principle "Business Continuity" (inside E10)
E16. Principle "Accessible-By-Default" (inside E11)
E17. Principle "Enterprise First" (inside E8)
E18. Principle "Security-By-Design" (inside E7)
E19. Principle "Buy What We Can and Build What We Must" (inside E12)
E20. Principle "Control Technical Diversity" (inside E9)
E21. Product "Enterprise Mission" (inside E14)
E22. Driver "Current Systems and Technology" (inside E14)
E23. BusinessRole "Enterprise Architecture"
E24. BusinessRole "Technology Architecture"
E25. Principle "Client Centric" (inside E8)
E26. Principle "Common Understanding and Trusted" (inside E11)
E27. Principle "Accessibility" (inside E10)
E28. CourseOfAction "Enterprise Plans" (inside E14)
E29. Driver "Emerging Industry Trends" (inside E14)
E30. Principle "Privacy-By-Design" (inside E7)
E31. BusinessRole "Security Architecture"
E32. Principle "Responsive Change Management" (inside E9)
E33. Principle "Technology Independence" (inside E12)
E34. Principle "Digital First" (inside E8)
E35. Principle "Value" (inside E10)
E36. CourseOfAction "Enterprise Strategic Initiatives" (inside E14)
E37. BusinessRole "Data Architecture"
E38. Principle "Shared Assets" (inside E11)
E39. Principle "Integrity-By-Design" (inside E7)
E40. Principle "Service Orientation" (inside E12)
E41. Principle "Quality Level Metrics (QLM) Approach" (inside E9)
E42. WorkPackage "Process Improvement" (inside E36)
E43. BusinessFunction "Quality Management" (inside E36)
E44. Principle "Mission-Driven" (inside E8)
E45. Principle "Reliable" (inside E10)
E46. Principle "Fit-for-Purpose" (inside E11)
E47. Principle "Interoperability" (inside E8)
E48. Value "EA Principles Value"
E49. Constraint "External Constraints" (inside E14)
E50. Principle "Cohesiveness" (inside E10)
E51. Principle "Managed Strategically" (inside E11)
E52. Value "Do The Right Thing" (inside E48)
E53. Constraint "Existing Legislation" (inside E49)
E54. Constraint "Potential Legislation" (inside E49)
E55. Value "Do EA Right" (inside E48)
E56. Principle "Optimize Services" (inside E10)
E57. Constraint "Market Factors" (inside E49)
E58. Constraint "Customer Expectations" (inside E57)
E59. Constraint "Time-To-Market Imperatives" (inside E57)
E60. BusinessProcess "Step 4 - Govern and Communicate EA Principles"
E61. BusinessProcess "Step 2- Definition of the EA Principles"
E62. BusinessRole "Additional Key Stakeholders"
E63. BusinessProcess "Govern Revisions" (inside E60)
E64. BusinessProcess "Agreement of Revisions" (inside E60)
E65. Requirement "Understandable Principles" (inside E61)
E66. BusinessCollaboration "Architecture Review Committee (ARC)"
E67. BusinessCollaboration "Enterprise Architecture Review Board (EARB)"
E68. Requirement "Consistent Principles" (inside E61)
E69. BusinessProcess "Step 1- Identification of the EA Principles"
E70. BusinessProcess "Step 3 - Revision of EA Principles"
E71. BusinessProcess "Step 5 - Leverage EA Principles"
E72. Requirement "Robust Principles" (inside E61)
E73. BusinessProcess "Communicate Revisions" (inside E60)
E74. BusinessProcess "Endorse Revisions" (inside E60)
E75. Requirement "Stable Principles" (inside E61)
E76. BusinessRole "Architecture Practitioner"
E77. BusinessRole "Solution Designer"
E78. Requirement "Complete Principles" (inside E61)
E79. BusinessRole "Senior Management"
E80. BusinessProcess "Champion EA Principles" (inside E60)

Relationships:
R1. Specialization from E23 to E24
R2. Specialization from E23 to E4
R3. Specialization from E23 to E37
R4. Specialization from E23 to E31
R5. Specialization from E23 to E13
R6. Serving from E6 to E23
R7. Influence from E14 to E5
R8. Triggering from E69 to E61
R9. Triggering from E61 to E70
R10. Triggering from E70 to E60
R11. Triggering from E60 to E71
R12. Triggering from E64 to E63
R13. Triggering from E63 to E74
R14. Triggering from E74 to E73
R15. Triggering from E73 to E80
R16. Assignment from E62 to E70
R17. Assignment from E79 to E80
R18. Association from E48 to E5
