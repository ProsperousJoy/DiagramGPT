Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 80 elements and 22 relationships.
Title: DevOps Business Functions

Elements:
E1. BusinessFunction "Approve Deployment"
E2. BusinessFunction "Monitor/Support"
E3. BusinessFunction "Plan"
E4. BusinessFunction "Define Success Criteria"
E5. BusinessFunction "UX/ Design"
E6. BusinessFunction "Build / Test"
E7. BusinessFunction "Intake"
E8. BusinessFunction "Deploy"
E9. BusinessFunction "Manage" (inside E2)
E10. BusinessFunction "UAT" (inside E1)
E11. BusinessFunction "Story Boarding" (inside E3)
E12. BusinessFunction "Prototyping" (inside E5)
E13. BusinessFunction "Build" (inside E6)
E14. BusinessFunction "Outcome Evaluation" (inside E7)
E15. BusinessFunction "Run" (inside E8)
E16. BusinessFunction "Monitor" (inside E2)
E17. OrJunction "Junction"
E18. OrJunction "Junction"
E19. BusinessFunction "Feedback" (inside E1)
E20. BusinessFunction "Test" (inside E6)
E21. BusinessFunction "Governnance"
E22. BusinessFunction "Management"
E23. BusinessFunction "Solution Delivery"
E24. BusinessFunction "Platform Operations"
E25. BusinessFunction "Business Service Management"
E26. BusinessFunction "Delivery"
E27. BusinessFunction "Support"
E28. BusinessFunction "Service Evaluation" (inside E21)
E29. BusinessFunction "Business Intake Management" (inside E22)
E30. BusinessFunction "API Design" (inside E23)
E31. BusinessFunction "API Development" (inside E23)
E32. BusinessFunction "API Exploring" (inside E23)
E33. BusinessFunction "API Gateway" (inside E24)
E34. BusinessFunction "Message Fabric" (inside E24)
E35. BusinessFunction "Event Broker" (inside E24)
E36. BusinessFunction "Service Level Management" (inside E26)
E37. BusinessFunction "Service Desk" (inside E27)
E38. BusinessFunction "SOA Services Monitoring" (inside E25)
E39. BusinessFunction "SOA Service Analytics" (inside E25)
E40. BusinessFunction "Service Direction" (inside E21)
E41. BusinessFunction "Service Procurement Management" (inside E22)
E42. BusinessFunction "API Security" (inside E23)
E43. BusinessFunction "API Subscription" (inside E23)
E44. BusinessFunction "API Publishing" (inside E23)
E45. BusinessFunction "API Store Operations" (inside E24)
E46. BusinessFunction "CI/CD Pipeline" (inside E24)
E47. BusinessFunction "Availability Management" (inside E26)
E48. BusinessFunction "Problem Management" (inside E27)
E49. BusinessFunction "API Monitoring" (inside E25)
E50. BusinessFunction "API Analytics" (inside E25)
E51. BusinessFunction "Service Monitoring Oversight" (inside E21)
E52. BusinessFunction "Service Contract Management" (inside E22)
E53. BusinessFunction "API Scaling" (inside E23)
E54. BusinessFunction "SOA Service Architecture" (inside E23)
E55. BusinessFunction "API Discovery" (inside E23)
E56. BusinessFunction "API Tooling Operations" (inside E24)
E57. BusinessFunction "MFT Operations" (inside E24)
E58. BusinessFunction "Continuity Management" (inside E26)
E59. BusinessFunction "Change Management" (inside E27)
E60. BusinessFunction "MFT Monitoring" (inside E25)
E61. BusinessFunction "MFT Analytics" (inside E25)
E62. BusinessFunction "Service Architecture Standards" (inside E21)
E63. BusinessFunction "Service Strategy Development" (inside E22)
E64. BusinessFunction "SOA Service Security" (inside E23)
E65. BusinessFunction "SOA Service CI/CD" (inside E23)
E66. BusinessFunction "API Testing" (inside E23)
E67. BusinessFunction "Service Bus Operations" (inside E24)
E68. BusinessFunction "SOA Operations" (inside E24)
E69. BusinessFunction "Financial Management" (inside E26)
E70. BusinessFunction "Incident Management" (inside E27)
E71. BusinessFunction "SOA Service Pattern Development" (inside E23)
E72. BusinessFunction "SOA Service Deployment" (inside E23)
E73. BusinessFunction "MFT Solution Development" (inside E23)
E74. BusinessFunction "Capacity Management" (inside E26)
E75. BusinessFunction "Release Management" (inside E27)
E76. BusinessFunction "Infrastructure" (inside E24)
E77. BusinessFunction "On-Premise Operations" (inside E76)
E78. BusinessFunction "Cloud Infrastructure Operations" (inside E76)
E79. BusinessFunction "Security Management" (inside E26)
E80. BusinessFunction "Configuration Management" (inside E27)

Relationships:
R1. Triggering from E7 to E3
R2. Composition from E7 to E21
R3. Triggering from E3 to E4
R4. Composition from E3 to E22
R5. Triggering from E4 to E5
R6. Triggering from E5 to E6
R7. Composition from E5 to E23
R8. Triggering from E8 to E2
R9. Composition from E8 to E24
R10. Triggering from E6 to E17 "Peer Review"
R11. Composition from E6 to E23
R12. Composition from E6 to E24
R13. Composition from E2 to E27
R14. Triggering from E2 to E7 "SAFe"
R15. Composition from E2 to E25
R16. Composition from E2 to E26
R17. Composition from E2 to E24
R18. Triggering from E17 to E1 "Pass"
R19. Triggering from E17 to E6 "Fail"
R20. Triggering from E18 to E8 "Yes"
R21. Triggering from E18 to E4 "No"
R22. Triggering from E1 to E18
