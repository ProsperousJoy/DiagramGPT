Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 80 elemen dan 22 hubungan.
Judul: DevOps Business Functions

Elemen:
E1. BusinessFunction "Approve Deployment"
E2. BusinessFunction "Monitor/Support"
E3. BusinessFunction "Plan"
E4. BusinessFunction "Define Success Criteria"
E5. BusinessFunction "UX/ Design"
E6. BusinessFunction "Build / Test"
E7. BusinessFunction "Intake"
E8. BusinessFunction "Deploy"
E9. BusinessFunction "Manage" (di dalam E2)
E10. BusinessFunction "UAT" (di dalam E1)
E11. BusinessFunction "Story Boarding" (di dalam E3)
E12. BusinessFunction "Prototyping" (di dalam E5)
E13. BusinessFunction "Build" (di dalam E6)
E14. BusinessFunction "Outcome Evaluation" (di dalam E7)
E15. BusinessFunction "Run" (di dalam E8)
E16. BusinessFunction "Monitor" (di dalam E2)
E17. OrJunction "Junction"
E18. OrJunction "Junction"
E19. BusinessFunction "Feedback" (di dalam E1)
E20. BusinessFunction "Test" (di dalam E6)
E21. BusinessFunction "Governnance"
E22. BusinessFunction "Management"
E23. BusinessFunction "Solution Delivery"
E24. BusinessFunction "Platform Operations"
E25. BusinessFunction "Business Service Management"
E26. BusinessFunction "Delivery"
E27. BusinessFunction "Support"
E28. BusinessFunction "Service Evaluation" (di dalam E21)
E29. BusinessFunction "Business Intake Management" (di dalam E22)
E30. BusinessFunction "API Design" (di dalam E23)
E31. BusinessFunction "API Development" (di dalam E23)
E32. BusinessFunction "API Exploring" (di dalam E23)
E33. BusinessFunction "API Gateway" (di dalam E24)
E34. BusinessFunction "Message Fabric" (di dalam E24)
E35. BusinessFunction "Event Broker" (di dalam E24)
E36. BusinessFunction "Service Level Management" (di dalam E26)
E37. BusinessFunction "Service Desk" (di dalam E27)
E38. BusinessFunction "SOA Services Monitoring" (di dalam E25)
E39. BusinessFunction "SOA Service Analytics" (di dalam E25)
E40. BusinessFunction "Service Direction" (di dalam E21)
E41. BusinessFunction "Service Procurement Management" (di dalam E22)
E42. BusinessFunction "API Security" (di dalam E23)
E43. BusinessFunction "API Subscription" (di dalam E23)
E44. BusinessFunction "API Publishing" (di dalam E23)
E45. BusinessFunction "API Store Operations" (di dalam E24)
E46. BusinessFunction "CI/CD Pipeline" (di dalam E24)
E47. BusinessFunction "Availability Management" (di dalam E26)
E48. BusinessFunction "Problem Management" (di dalam E27)
E49. BusinessFunction "API Monitoring" (di dalam E25)
E50. BusinessFunction "API Analytics" (di dalam E25)
E51. BusinessFunction "Service Monitoring Oversight" (di dalam E21)
E52. BusinessFunction "Service Contract Management" (di dalam E22)
E53. BusinessFunction "API Scaling" (di dalam E23)
E54. BusinessFunction "SOA Service Architecture" (di dalam E23)
E55. BusinessFunction "API Discovery" (di dalam E23)
E56. BusinessFunction "API Tooling Operations" (di dalam E24)
E57. BusinessFunction "MFT Operations" (di dalam E24)
E58. BusinessFunction "Continuity Management" (di dalam E26)
E59. BusinessFunction "Change Management" (di dalam E27)
E60. BusinessFunction "MFT Monitoring" (di dalam E25)
E61. BusinessFunction "MFT Analytics" (di dalam E25)
E62. BusinessFunction "Service Architecture Standards" (di dalam E21)
E63. BusinessFunction "Service Strategy Development" (di dalam E22)
E64. BusinessFunction "SOA Service Security" (di dalam E23)
E65. BusinessFunction "SOA Service CI/CD" (di dalam E23)
E66. BusinessFunction "API Testing" (di dalam E23)
E67. BusinessFunction "Service Bus Operations" (di dalam E24)
E68. BusinessFunction "SOA Operations" (di dalam E24)
E69. BusinessFunction "Financial Management" (di dalam E26)
E70. BusinessFunction "Incident Management" (di dalam E27)
E71. BusinessFunction "SOA Service Pattern Development" (di dalam E23)
E72. BusinessFunction "SOA Service Deployment" (di dalam E23)
E73. BusinessFunction "MFT Solution Development" (di dalam E23)
E74. BusinessFunction "Capacity Management" (di dalam E26)
E75. BusinessFunction "Release Management" (di dalam E27)
E76. BusinessFunction "Infrastructure" (di dalam E24)
E77. BusinessFunction "On-Premise Operations" (di dalam E76)
E78. BusinessFunction "Cloud Infrastructure Operations" (di dalam E76)
E79. BusinessFunction "Security Management" (di dalam E26)
E80. BusinessFunction "Configuration Management" (di dalam E27)

Hubungan:
R1. Triggering dari E7 ke E3
R2. Composition dari E7 ke E21
R3. Triggering dari E3 ke E4
R4. Composition dari E3 ke E22
R5. Triggering dari E4 ke E5
R6. Triggering dari E5 ke E6
R7. Composition dari E5 ke E23
R8. Triggering dari E8 ke E2
R9. Composition dari E8 ke E24
R10. Triggering dari E6 ke E17 "Peer Review"
R11. Composition dari E6 ke E23
R12. Composition dari E6 ke E24
R13. Composition dari E2 ke E27
R14. Triggering dari E2 ke E7 "SAFe"
R15. Composition dari E2 ke E25
R16. Composition dari E2 ke E26
R17. Composition dari E2 ke E24
R18. Triggering dari E17 ke E1 "Pass"
R19. Triggering dari E17 ke E6 "Fail"
R20. Triggering dari E18 ke E8 "Yes"
R21. Triggering dari E18 ke E4 "No"
R22. Triggering dari E1 ke E18
