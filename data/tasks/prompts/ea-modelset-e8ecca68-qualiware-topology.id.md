Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 56 elemen dan 30 hubungan.
Judul: QualiWare Topology

Elemen:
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
E12. Node "QualiWare On Premises" (di dalam E8)
E13. Node "QualiWare Cloud (Consolidated)" (di dalam E9)
E14. BusinessRole "Business Architecture" (di dalam E10)
E15. BusinessRole "Security Architecture" (di dalam E10)
E16. Device "SAVE-D"
E17. TechnologyInterface "QualiWare QLM" (di dalam E12)
E18. SystemSoftware "QualiWare 10.4" (di dalam E12)
E19. SystemSoftware "QualiWare 10.X+ (System Software)" (di dalam E13)
E20. BusinessRole "Data Architecture" (di dalam E10)
E21. BusinessRole "Application Architecture" (di dalam E10)
E22. Representation "ArchiMate 3.1 Notation (Representation)"
E23. BusinessRole "Technology Architecture" (di dalam E10)
E24. BusinessRole "Solution Architecture" (di dalam E10)
E25. BusinessRole "QualiWare Cloud Provider (Business Role)"
E26. Node "QualiWare Cloud" (di dalam E8)
E27. SystemSoftware "QualiWare 10.4 (System Software)" (di dalam E26)
E28. Grouping "EA Repository-Related Principles (Grouping)"
E29. BusinessCollaboration "BDM Enterprise Architecture Working Group (EA WG) (Business Collaboration)"
E30. BusinessCollaboration "BDM Architecture Review Committee (ARC) (Business Collaboration)"
E31. Principle "Open Standards Based" (di dalam E28)
E32. Principle "Common Understanding and Trusted" (di dalam E28)
E33. Principle "Ensure Secure Access To Systems & Services" (di dalam E28)
E34. Principle "Reliable" (di dalam E28)
E35. Principle "Collaborate Widely" (di dalam E28)
E36. Principle "Responsive Change Management" (di dalam E28)
E37. Principle "Promote Enterprise Horizontal Enablement" (di dalam E28)
E38. Principle "Enterprise First" (di dalam E28)
E39. Gap "Protected-B Certification (Gap)"
E40. ImplementationEvent "Procurement of Additional Licenses (Implementation Event)"
E41. BusinessCollaboration "BDM Architecture Content Creation (Business Collaboration)"
E42. Principle "Continuous Improvement" (di dalam E28)
E43. Principle "Design For Interoperability" (di dalam E28)
E44. Principle "Use & Share Data Openly, Ethically, Securely" (di dalam E28)
E45. Principle "Shared Assets" (di dalam E28)
E46. BusinessRole "Benefits Application Delivery (BAD) (Business Role)" (di dalam E41)
E47. BusinessRole "Technology Platform (Business Role)" (di dalam E41)
E48. Representation "BDM Architecture QualiWare Templates Suite (Representation)"
E49. Principle "Simplicity and Reusability" (di dalam E28)
E50. Principle "Use Public Cloud-Hosted SaaS" (di dalam E28)
E51. Principle "Work In The Open By Default" (di dalam E28)
E52. Principle "Use Cloud First" (di dalam E28)
E53. Principle "Consistency" (di dalam E28)
E54. BusinessRole "Digital Expreience and Client Data (DECD) (Business Role)" (di dalam E41)
E55. BusinessRole "Service Delivery Hub (SDH) (Business Role)" (di dalam E41)
E56. BusinessRole "BDM EA Team (Business Role)"

Hubungan:
R1. Association dari E25 ke E4
R2. Serving dari E10 ke E29
R3. Flow dari E10 ke E16
R4. Flow dari E12 ke E26
R5. Assignment dari E18 ke E11
R6. Flow dari E26 ke E12 "Bi-Directional QualiWare Cloud-and-On Prem Synchronization"
R7. Assignment dari E26 ke E25
R8. Assignment dari E27 ke E41
R9. Assignment dari E27 ke E11
R10. Assignment dari E27 ke E56
R11. Assignment dari E13 ke E25
R12. Assignment dari E19 ke E10
R13. Assignment dari E19 ke E11
R14. Assignment dari E19 ke E41
R15. Assignment dari E19 ke E56
R16. Association dari E5 ke E4
R17. Association dari E39 ke E26
R18. Triggering dari E4 ke E6
R19. Aggregation dari E41 ke E56 "Governance & Oversight"
R20. Association dari E40 ke E27
R21. Serving dari E56 ke E29
R22. Serving dari E29 ke E30
R23. Aggregation dari E30 ke E47
R24. Aggregation dari E30 ke E46
R25. Aggregation dari E30 ke E54
R26. Aggregation dari E30 ke E55
R27. Aggregation dari E30 ke E56
R28. Flow dari E16 ke E17
R29. Association dari E22 ke E10
R30. Association dari E48 ke E41
