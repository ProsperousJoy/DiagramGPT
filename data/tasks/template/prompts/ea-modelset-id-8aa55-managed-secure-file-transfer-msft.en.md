Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 56 elements and 7 relationships.
Title: Managed Secure File Transfer (MSFT)

Elements:
E1. Label "Managed Secure File Transfer (MSFT) EA Overview"
E2. Label "Managed Secure File Transfer (MSFT) Services is the provision of secure file transfer between two secure points. This protected B service provides bi-directional and secure file transfers between users, systems and applications. MSFT Services handles any type of file, and sizes up to the Gigabit range. The security portion of MSFT Services has been developed and accredited using Entrust's Public Key Infrastructure (PKI) product. Entrust's PKI provides data integrity, confidentiality, proof services, authentication, access controls and non-repudiation. For more information, visit the MSFT home or the ITS Product Catalogue or contact your departmental Client Relationship Manager (CRM)."
E3. Label "v0.1.20211220"
E4. Label "https://www.gcpedia.gc.ca/wiki/Product_catalogue/Managed_Secure_File_Transfer_Services"
E5. Label "https://service.ssc-spc.gc.ca/en/services/infrastructure/network-infra/msft-admin"
E6. Grouping "MSFT General Features"
E7. Grouping "MSFT Add-On Features"
E8. Capability "Securely Transfer Files"
E9. Grouping "MSFT's Three (3) Client Types"
E10. Path "TLS/SSL Connection Between Client and Server" (inside E6)
E11. Capability "Strong Authentication (using myKEY)" (inside E6)
E12. Capability "Access Control Via Authorized List of Users-to-Servers" (inside E6)
E13. ApplicationService "Crunch / De-crunch" (inside E7)
E14. ApplicationService "Line Converter" (inside E7)
E15. TechnologyInterface "Java Application Installed On A Server Machine" (inside E9)
E16. ApplicationInterface "Hub-and-Spoke Exchange Pattern"
E17. ApplicationService "File Redirector Utility (FRU)" (inside E7)
E18. ApplicationService "Sendmail" (inside E7)
E19. BusinessProcess "Issuance Of A Valid Key" (inside E6)
E20. Capability "Data Integrity & Confidentiality (File Encryption / Decryption)" (inside E6)
E21. TechnologyService "Proof Services (File Signing/Verifying)" (inside E6)
E22. TechnologyInterface "Java Client Accessed Only Through A Browser" (inside E9)
E23. ApplicationInterface "Peer-to-Peer Exchange Pattern"
E24. ApplicationService "Eventmail" (inside E7)
E25. Requirement "Protected-B Certification"
E26. TechnologyService "File Compression / Decompression" (inside E6)
E27. Capability "Server Scalability ("Capable")" (inside E6)
E28. Capability "Controlled Server Access" (inside E6)
E29. Grouping "MSFT - NOT INCLUDED but Required"
E30. TechnologyInterface "Standalone Station" (inside E9)
E31. ApplicationInterface "Client-Pull Exchange Pattern"
E32. TechnologyService "myKEY" (inside E29)
E33. Contract "MSFT Terms and Conditions"
E34. TechnologyService "Desktop / Application Integration" (inside E29)
E35. Capability "Controlled File Transfer" (inside E6)
E36. Capability "Email Notification" (inside E6)
E37. TechnologyService "Activity Logging & Reporting" (inside E6)
E38. TechnologyService "File Malware Scanning" (inside E29)
E39. Grouping "MSFT - Documents"
E40. ApplicationInterface "Web / Browser Access" (inside E6)
E41. Resource "Requirements Gathering Checklist" (inside E39)
E42. Resource "Platform Readiness Guide" (inside E39)
E43. Node "SFT Client Node"
E44. Resource "Operations/User Guide" (inside E39)
E45. Resource "SFT Client User Guide for SFT Client Version 2.x" (inside E39)
E46. Grouping "MSFT - Policies & Guidelines - MITS Principles"
E47. Node "MSFT Hub Node"
E48. Principle "Decision-Making Requires Continuous Risk Management" (inside E46)
E49. Principle "IT Security Practices Need To Reflect the Changing Environment" (inside E46)
E50. Resource "Architecture Document" (inside E39)
E51. Node "MSFT Target Node(s)"
E52. Principle "The Government of Canada Is A Single Entity" (inside E46)
E53. Principle "Working Together To Support IT Security" (inside E46)
E54. Principle "Service Delivery Requires IT Security" (inside E46)
E55. ApplicationInterface "MSFT Client Web"
E56. BusinessObject "Operational Security Standard: Management of Information Technology Security (MITS)"

Relationships:
R1. Association from E30 to E31
R2. Association from E15 to E16
R3. Association from E15 to E23
R4. Association from E22 to E31
R5. Association from E43 to E51 "Peer-to-Peer"
R6. Association from E43 to E47
R7. Association from E47 to E51
