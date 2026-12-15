Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 56 elements and 30 relationships.
Title: QualiWare Topology

Elements:
E1. Label "GC From QualiWare CoP Meeting: [2021-06-09 2:47 p.m.] Kevin O'Rourke (Guest) CloseReach anticipates having a Protected B enclosure available in early September. Please fee free to reach out to me at kevin@closereach.ca for additional details."
E2. Goal "Open & Transparent Architecture Work (Goal)"
E3. Requirement "Non-GC Network Access To EA Repository (Requirement)"
E4. ImplementationEvent "Protected-B Certification of QualiWare Cloud"
E5. Plateau "Current State QualiWare Topology (Plateau)"
E6. Plateau "Future State QualiWare Topology (Plateau)"
E7. CourseOfAction "Promote Key Content To Base (Course of Action)"
E8. Grouping "ESDC EA Repository Topology (CURRENT) (Grouping)"
E9. Grouping "ESDC EA Repository Topology (FUTURE) (Grouping)"
E10. BusinessCollaboration "ESDC EA Content Creation"
E11. BusinessRole "ESDC QualiWare Application Management (Business Role)"
E12. Node "QualiWare On Premises" (inside E8)
E13. Node "QualiWare Cloud (Consolidated)" (inside E9)
E14. BusinessRole "Business Architecture" (inside E10)
E15. BusinessRole "Security Architecture" (inside E10)
E16. Device "SAVE-D"
E17. TechnologyInterface "QualiWare QLM" (inside E12)
E18. SystemSoftware "QualiWare 10.4" (inside E12)
E19. SystemSoftware "QualiWare 10.X+ (System Software)" (inside E13)
E20. BusinessRole "Data Architecture" (inside E10)
E21. BusinessRole "Application Architecture" (inside E10)
E22. Representation "ArchiMate 3.1 Notation (Representation)"
E23. BusinessRole "Technology Architecture" (inside E10)
E24. BusinessRole "Solution Architecture" (inside E10)
E25. BusinessRole "QualiWare Cloud Provider (Business Role)"
E26. Node "QualiWare Cloud" (inside E8)
E27. SystemSoftware "QualiWare 10.4 (System Software)" (inside E26)
E28. Grouping "EA Repository-Related Principles (Grouping)"
E29. BusinessCollaboration "BDM Enterprise Architecture Working Group (EA WG) (Business Collaboration)"
E30. BusinessCollaboration "BDM Architecture Review Committee (ARC) (Business Collaboration)"
E31. Principle "Open Standards Based" (inside E28)
E32. Principle "Common Understanding and Trusted" (inside E28)
E33. Principle "Ensure Secure Access To Systems & Services" (inside E28)
E34. Principle "Reliable" (inside E28)
E35. Principle "Collaborate Widely" (inside E28)
E36. Principle "Responsive Change Management" (inside E28)
E37. Principle "Promote Enterprise Horizontal Enablement" (inside E28)
E38. Principle "Enterprise First" (inside E28)
E39. Gap "Protected-B Certification (Gap)"
E40. ImplementationEvent "Procurement of Additional Licenses (Implementation Event)"
E41. BusinessCollaboration "BDM Architecture Content Creation (Business Collaboration)"
E42. Principle "Continuous Improvement" (inside E28)
E43. Principle "Design For Interoperability" (inside E28)
E44. Principle "Use & Share Data Openly, Ethically, Securely" (inside E28)
E45. Principle "Shared Assets" (inside E28)
E46. BusinessRole "Benefits Application Delivery (BAD) (Business Role)" (inside E41)
E47. BusinessRole "Technology Platform (Business Role)" (inside E41)
E48. Representation "BDM Architecture QualiWare Templates Suite (Representation)"
E49. Principle "Simplicity and Reusability" (inside E28)
E50. Principle "Use Public Cloud-Hosted SaaS" (inside E28)
E51. Principle "Work In The Open By Default" (inside E28)
E52. Principle "Use Cloud First" (inside E28)
E53. Principle "Consistency" (inside E28)
E54. BusinessRole "Digital Expreience and Client Data (DECD) (Business Role)" (inside E41)
E55. BusinessRole "Service Delivery Hub (SDH) (Business Role)" (inside E41)
E56. BusinessRole "BDM EA Team (Business Role)"

Relationships:
R1. Association from E25 to E4
R2. Serving from E10 to E29
R3. Flow from E10 to E16
R4. Flow from E12 to E26
R5. Assignment from E18 to E11
R6. Flow from E26 to E12 "Bi-Directional QualiWare Cloud-and-On Prem Synchronization"
R7. Assignment from E26 to E25
R8. Assignment from E27 to E41
R9. Assignment from E27 to E11
R10. Assignment from E27 to E56
R11. Assignment from E13 to E25
R12. Assignment from E19 to E10
R13. Assignment from E19 to E11
R14. Assignment from E19 to E41
R15. Assignment from E19 to E56
R16. Association from E5 to E4
R17. Association from E39 to E26
R18. Triggering from E4 to E6
R19. Aggregation from E41 to E56 "Governance & Oversight"
R20. Association from E40 to E27
R21. Serving from E56 to E29
R22. Serving from E29 to E30
R23. Aggregation from E30 to E47
R24. Aggregation from E30 to E46
R25. Aggregation from E30 to E54
R26. Aggregation from E30 to E55
R27. Aggregation from E30 to E56
R28. Flow from E16 to E17
R29. Association from E22 to E10
R30. Association from E48 to E41
