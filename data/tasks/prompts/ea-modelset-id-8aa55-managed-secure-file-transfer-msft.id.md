Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 56 elemen dan 7 hubungan.
Judul: Managed Secure File Transfer (MSFT)

Elemen:
E1. Label "Managed Secure File Transfer (MSFT) EA Overview"
E2. Label "Managed Secure File Transfer (MSFT) Services is the provision of secure file transfer between two secure points. This protected B service provides bi-directional and secure file transfers between users, systems and applications. MSFT Services handles any type of file, and sizes up to the Gigabit range. The security portion of MSFT Services has been developed and accredited using Entrust's Public Key Infrastructure (PKI) product. Entrust's PKI provides data integrity, confidentiality, proof services, authentication, access controls and non-repudiation. For more information, visit the MSFT home or the ITS Product Catalogue or contact your departmental Client Relationship Manager (CRM)."
E3. Label "v0.1.20211220"
E4. Label "https://www.gcpedia.gc.ca/wiki/Product_catalogue/Managed_Secure_File_Transfer_Services"
E5. Label "https://service.ssc-spc.gc.ca/en/services/infrastructure/network-infra/msft-admin"
E6. Grouping "MSFT General Features"
E7. Grouping "MSFT Add-On Features"
E8. Capability "Securely Transfer Files"
E9. Grouping "MSFT's Three (3) Client Types"
E10. Path "TLS/SSL Connection Between Client and Server" (di dalam E6)
E11. Capability "Strong Authentication (using myKEY)" (di dalam E6)
E12. Capability "Access Control Via Authorized List of Users-to-Servers" (di dalam E6)
E13. ApplicationService "Crunch / De-crunch" (di dalam E7)
E14. ApplicationService "Line Converter" (di dalam E7)
E15. TechnologyInterface "Java Application Installed On A Server Machine" (di dalam E9)
E16. ApplicationInterface "Hub-and-Spoke Exchange Pattern"
E17. ApplicationService "File Redirector Utility (FRU)" (di dalam E7)
E18. ApplicationService "Sendmail" (di dalam E7)
E19. BusinessProcess "Issuance Of A Valid Key" (di dalam E6)
E20. Capability "Data Integrity & Confidentiality (File Encryption / Decryption)" (di dalam E6)
E21. TechnologyService "Proof Services (File Signing/Verifying)" (di dalam E6)
E22. TechnologyInterface "Java Client Accessed Only Through A Browser" (di dalam E9)
E23. ApplicationInterface "Peer-to-Peer Exchange Pattern"
E24. ApplicationService "Eventmail" (di dalam E7)
E25. Requirement "Protected-B Certification"
E26. TechnologyService "File Compression / Decompression" (di dalam E6)
E27. Capability "Server Scalability ("Capable")" (di dalam E6)
E28. Capability "Controlled Server Access" (di dalam E6)
E29. Grouping "MSFT - NOT INCLUDED but Required"
E30. TechnologyInterface "Standalone Station" (di dalam E9)
E31. ApplicationInterface "Client-Pull Exchange Pattern"
E32. TechnologyService "myKEY" (di dalam E29)
E33. Contract "MSFT Terms and Conditions"
E34. TechnologyService "Desktop / Application Integration" (di dalam E29)
E35. Capability "Controlled File Transfer" (di dalam E6)
E36. Capability "Email Notification" (di dalam E6)
E37. TechnologyService "Activity Logging & Reporting" (di dalam E6)
E38. TechnologyService "File Malware Scanning" (di dalam E29)
E39. Grouping "MSFT - Documents"
E40. ApplicationInterface "Web / Browser Access" (di dalam E6)
E41. Resource "Requirements Gathering Checklist" (di dalam E39)
E42. Resource "Platform Readiness Guide" (di dalam E39)
E43. Node "SFT Client Node"
E44. Resource "Operations/User Guide" (di dalam E39)
E45. Resource "SFT Client User Guide for SFT Client Version 2.x" (di dalam E39)
E46. Grouping "MSFT - Policies & Guidelines - MITS Principles"
E47. Node "MSFT Hub Node"
E48. Principle "Decision-Making Requires Continuous Risk Management" (di dalam E46)
E49. Principle "IT Security Practices Need To Reflect the Changing Environment" (di dalam E46)
E50. Resource "Architecture Document" (di dalam E39)
E51. Node "MSFT Target Node(s)"
E52. Principle "The Government of Canada Is A Single Entity" (di dalam E46)
E53. Principle "Working Together To Support IT Security" (di dalam E46)
E54. Principle "Service Delivery Requires IT Security" (di dalam E46)
E55. ApplicationInterface "MSFT Client Web"
E56. BusinessObject "Operational Security Standard: Management of Information Technology Security (MITS)"

Hubungan:
R1. Association dari E30 ke E31
R2. Association dari E15 ke E16
R3. Association dari E15 ke E23
R4. Association dari E22 ke E31
R5. Association dari E43 ke E51 "Peer-to-Peer"
R6. Association dari E43 ke E47
R7. Association dari E47 ke E51
