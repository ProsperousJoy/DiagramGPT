Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 75 elemen dan 19 hubungan.
Judul: Cyber Security Operation Centre (CSOC) Log Monitoring

Elemen:
E1. Label "Cyber Security Operation Centre (CSOC) Log Monitoring - Enterprise Security Architecture Model & Strategy"
E2. Capability "HUB: Centralized Log Monitoring Security Capabilities"
E3. Capability "SIEM" (di dalam E2)
E4. Capability "CCCS Cyber Defence" (di dalam E2)
E5. Capability "Infrastructure Visbility & Awareness for Security (IVAS)" (di dalam E3)
E6. Capability "Cyber Threat Monitoring, Detection & Assessment" (di dalam E4)
E7. Capability "Event Correlation & Behaviour Analysis (ECBA)" (di dalam E3)
E8. Capability "Incident Response & Support" (di dalam E4)
E9. Capability "Securirty Orchestration, Automation & Response (SOAR)" (di dalam E3)
E10. Capability "CCCS Dynamic Defence (sensors)" (di dalam E4)
E11. Capability "Central Logging Service" (di dalam E3)
E12. Stakeholder "Stakeholders"
E13. Stakeholder "SSC" (di dalam E12)
E14. Stakeholder "CCCS" (di dalam E12)
E15. Stakeholder "ESDC" (di dalam E12)
E16. Driver "Drivers"
E17. Driver "Efficiency" (di dalam E16)
E18. Driver "Leverage GC common services" (di dalam E16)
E19. Driver "Cost & Risk Sharing" (di dalam E16)
E20. Assessment "Assessments"
E21. Assessment "Log Data Growth & Proliferation" (di dalam E20)
E22. Assessment "Improve Data Masking" (di dalam E20)
E23. Assessment "Inadequate Event Logging Standardization" (di dalam E20)
E24. Assessment "Limited SOC Resources & Expertise" (di dalam E20)
E25. Goal "Goals"
E26. Goal "Reduce Resouces & Technical Dependence" (di dalam E25)
E27. Goal "Balance TCO with SOC Investments" (di dalam E25)
E28. Goal "Standardize Data logging" (di dalam E25)
E29. Goal "Ensure Security & Privacy" (di dalam E25)
E30. Principle "Principle/Guidance"
E31. CourseOfAction "Enterprise Strategies:"
E32. Principle "Event Logging Guidance" (di dalam E30)
E33. CourseOfAction "Unified Log Management & Analytics Approach" (di dalam E31)
E34. CourseOfAction "Spoke and Hub Service Model" (di dalam E31)
E35. Principle "Enterprise Architecture Guidances" (di dalam E30)
E36. CourseOfAction "Data Masking Strategy" (di dalam E31)
E37. CourseOfAction "Event Logging Standization" (di dalam E31)
E38. Principle "IT Security Guidances" (di dalam E30)
E39. CourseOfAction "Leverage of AI, ML & Automation" (di dalam E31)
E40. Principle "Zero Trust Principle" (di dalam E30)
E41. Capability "SPOKE (ESDC): Centralized Log Monitoring Security Capabilities"
E42. Capability "Data Masking" (di dalam E41)
E43. Artifact "Data Logs" (di dalam E41)
E44. Artifact "Network Logs" (di dalam E43)
E45. Artifact "Infrastructure Logs" (di dalam E43)
E46. Artifact "Application Logs" (di dalam E43)
E47. Artifact "Cloud/DC Logs" (di dalam E43)
E48. Capability "Network Monitoring" (di dalam E41)
E49. Capability "Infrastructure Monitoring" (di dalam E41)
E50. Capability "Application Monitoring" (di dalam E41)
E51. Capability "Data Centre/Cloud Monitoring" (di dalam E41)
E52. Capability "Network IDS/IPS" (di dalam E48)
E53. Capability "CASB" (di dalam E49)
E54. Capability "APT/Anti-malware Detection" (di dalam E49)
E55. Capability "DNS/DHCP Security" (di dalam E49)
E56. Capability "Application Security" (di dalam E50)
E57. Capability "Data Centre Security" (di dalam E51)
E58. Capability "Secure Networks e.g. VPN" (di dalam E48)
E59. Capability "ICAM" (di dalam E49)
E60. Capability "Firewalls" (di dalam E49)
E61. Capability "Secure Web/Email Gateways" (di dalam E49)
E62. Capability "Database Security" (di dalam E50)
E63. Capability "Cloud Security" (di dalam E51)
E64. Capability "Network Access Control" (di dalam E48)
E65. Capability "DOS/DDOS Prevention" (di dalam E49)
E66. Capability "Vulnerability Management" (di dalam E49)
E67. Capability "HIDS/HIPS" (di dalam E49)
E68. Capability "Network Devices" (di dalam E48)
E69. Capability "SIEM" (di dalam E49)
E70. Capability "Endpoint Detection Response" (di dalam E49)
E71. Capability "Data Security e.g. DLP" (di dalam E49)
E72. Capability "Network Flow e.g. Netflow" (di dalam E48)
E73. Capability "Servers" (di dalam E49)
E74. Capability "Mainframes" (di dalam E49)
E75. Label "Additional notes on Strategies: 1. Adapt Soke and Hub Service Model - centralized SIEM service (SIEM Hub): subscrib to SSC or do it all in-house - Spokes are data sources feeding to the Hub - SIEM is the central piece linking all SOC tools 2. Data Masking (DM) Stragegy Mask sensitive data in logs by: - Use custom code to auto-check the presence of sensitive data every time a message gets logged - leaverage vendor capabilities of masking sensitive data - Leverage data filters in log agent configurations that anonymize sensitive data before the log data is transmittted to log server - Explore investing an Enterprise DM tool. 3. Standardize what to log per data source - Leverage GC Event Log Strategy 4. Unify and consolidate logs for monitoring 5. Leverage advance technologies in AI, ML and automation"

Hubungan:
R1. Realization dari E31 ke E25 "Realization"
R2. Realization dari E31 ke E30 "Realization"
R3. Association dari E16 ke E25
R4. Association dari E16 ke E20
R5. Association dari E20 ke E25
R6. Association dari E12 ke E16
R7. Association dari E13 ke E14
R8. Association dari E15 ke E14
R9. Association dari E15 ke E13
R10. Realization dari E41 ke E31 "Realization"
R11. Flow dari E42 ke E2 "Data Feed"
R12. Association dari E43 ke E42
R13. Association dari E44 ke E48
R14. Association dari E45 ke E49
R15. Association dari E46 ke E50
R16. Association dari E47 ke E51
R17. Realization dari E30 ke E25 "Realization"
R18. Realization dari E2 ke E31 "Realization"
R19. Flow dari E3 ke E4 "Data feed"
