Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 75 elements and 19 relationships.
Title: Cyber Security Operation Centre (CSOC) Log Monitoring

Elements:
E1. Label "Cyber Security Operation Centre (CSOC) Log Monitoring - Enterprise Security Architecture Model & Strategy"
E2. Capability "HUB: Centralized Log Monitoring Security Capabilities"
E3. Capability "SIEM" (inside E2)
E4. Capability "CCCS Cyber Defence" (inside E2)
E5. Capability "Infrastructure Visbility & Awareness for Security (IVAS)" (inside E3)
E6. Capability "Cyber Threat Monitoring, Detection & Assessment" (inside E4)
E7. Capability "Event Correlation & Behaviour Analysis (ECBA)" (inside E3)
E8. Capability "Incident Response & Support" (inside E4)
E9. Capability "Securirty Orchestration, Automation & Response (SOAR)" (inside E3)
E10. Capability "CCCS Dynamic Defence (sensors)" (inside E4)
E11. Capability "Central Logging Service" (inside E3)
E12. Stakeholder "Stakeholders"
E13. Stakeholder "SSC" (inside E12)
E14. Stakeholder "CCCS" (inside E12)
E15. Stakeholder "ESDC" (inside E12)
E16. Driver "Drivers"
E17. Driver "Efficiency" (inside E16)
E18. Driver "Leverage GC common services" (inside E16)
E19. Driver "Cost & Risk Sharing" (inside E16)
E20. Assessment "Assessments"
E21. Assessment "Log Data Growth & Proliferation" (inside E20)
E22. Assessment "Improve Data Masking" (inside E20)
E23. Assessment "Inadequate Event Logging Standardization" (inside E20)
E24. Assessment "Limited SOC Resources & Expertise" (inside E20)
E25. Goal "Goals"
E26. Goal "Reduce Resouces & Technical Dependence" (inside E25)
E27. Goal "Balance TCO with SOC Investments" (inside E25)
E28. Goal "Standardize Data logging" (inside E25)
E29. Goal "Ensure Security & Privacy" (inside E25)
E30. Principle "Principle/Guidance"
E31. CourseOfAction "Enterprise Strategies:"
E32. Principle "Event Logging Guidance" (inside E30)
E33. CourseOfAction "Unified Log Management & Analytics Approach" (inside E31)
E34. CourseOfAction "Spoke and Hub Service Model" (inside E31)
E35. Principle "Enterprise Architecture Guidances" (inside E30)
E36. CourseOfAction "Data Masking Strategy" (inside E31)
E37. CourseOfAction "Event Logging Standization" (inside E31)
E38. Principle "IT Security Guidances" (inside E30)
E39. CourseOfAction "Leverage of AI, ML & Automation" (inside E31)
E40. Principle "Zero Trust Principle" (inside E30)
E41. Capability "SPOKE (ESDC): Centralized Log Monitoring Security Capabilities"
E42. Capability "Data Masking" (inside E41)
E43. Artifact "Data Logs" (inside E41)
E44. Artifact "Network Logs" (inside E43)
E45. Artifact "Infrastructure Logs" (inside E43)
E46. Artifact "Application Logs" (inside E43)
E47. Artifact "Cloud/DC Logs" (inside E43)
E48. Capability "Network Monitoring" (inside E41)
E49. Capability "Infrastructure Monitoring" (inside E41)
E50. Capability "Application Monitoring" (inside E41)
E51. Capability "Data Centre/Cloud Monitoring" (inside E41)
E52. Capability "Network IDS/IPS" (inside E48)
E53. Capability "CASB" (inside E49)
E54. Capability "APT/Anti-malware Detection" (inside E49)
E55. Capability "DNS/DHCP Security" (inside E49)
E56. Capability "Application Security" (inside E50)
E57. Capability "Data Centre Security" (inside E51)
E58. Capability "Secure Networks e.g. VPN" (inside E48)
E59. Capability "ICAM" (inside E49)
E60. Capability "Firewalls" (inside E49)
E61. Capability "Secure Web/Email Gateways" (inside E49)
E62. Capability "Database Security" (inside E50)
E63. Capability "Cloud Security" (inside E51)
E64. Capability "Network Access Control" (inside E48)
E65. Capability "DOS/DDOS Prevention" (inside E49)
E66. Capability "Vulnerability Management" (inside E49)
E67. Capability "HIDS/HIPS" (inside E49)
E68. Capability "Network Devices" (inside E48)
E69. Capability "SIEM" (inside E49)
E70. Capability "Endpoint Detection Response" (inside E49)
E71. Capability "Data Security e.g. DLP" (inside E49)
E72. Capability "Network Flow e.g. Netflow" (inside E48)
E73. Capability "Servers" (inside E49)
E74. Capability "Mainframes" (inside E49)
E75. Label "Additional notes on Strategies: 1. Adapt Soke and Hub Service Model - centralized SIEM service (SIEM Hub): subscrib to SSC or do it all in-house - Spokes are data sources feeding to the Hub - SIEM is the central piece linking all SOC tools 2. Data Masking (DM) Stragegy Mask sensitive data in logs by: - Use custom code to auto-check the presence of sensitive data every time a message gets logged - leaverage vendor capabilities of masking sensitive data - Leverage data filters in log agent configurations that anonymize sensitive data before the log data is transmittted to log server - Explore investing an Enterprise DM tool. 3. Standardize what to log per data source - Leverage GC Event Log Strategy 4. Unify and consolidate logs for monitoring 5. Leverage advance technologies in AI, ML and automation"

Relationships:
R1. Realization from E31 to E25 "Realization"
R2. Realization from E31 to E30 "Realization"
R3. Association from E16 to E25
R4. Association from E16 to E20
R5. Association from E20 to E25
R6. Association from E12 to E16
R7. Association from E13 to E14
R8. Association from E15 to E14
R9. Association from E15 to E13
R10. Realization from E41 to E31 "Realization"
R11. Flow from E42 to E2 "Data Feed"
R12. Association from E43 to E42
R13. Association from E44 to E48
R14. Association from E45 to E49
R15. Association from E46 to E50
R16. Association from E47 to E51
R17. Realization from E30 to E25 "Realization"
R18. Realization from E2 to E31 "Realization"
R19. Flow from E3 to E4 "Data feed"
