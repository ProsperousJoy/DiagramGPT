Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 50 elemen dan 11 hubungan.
Judul: Lite-2021-IITB-10 SDIV-MVP2 for CSLP

Elemen:
E1. Label "Lite-2021-IITB-10 SDIV-MVP2 for CSLP."
E2. BusinessRole "Credential Substitution User (Business Role)"
E3. BusinessRole "Existing User (Business Role)"
E4. BusinessRole "New User (Business Role)"
E5. Stakeholder "Executive Sponsor (Stakeholder)"
E6. Stakeholder "Business Lead (Stakeholder)"
E7. Grouping "REQUIREMENTS ELICITATION"
E8. BusinessFunction "Canada Student Loan Program (Business Function)"
E9. Assessment "Key Stakeholder Business Needs (Assessment)" (di dalam E7)
E10. Stakeholder "Stakeholder Branch Lead (Stakeholder)"
E11. Stakeholder "Stakeholder Sponsor (Stakeholder)"
E12. ImplementationEvent "Future Release (Implementation Event)"
E13. ApplicationService "My Service Canada Account (MSCA) (Application Service)"
E14. ApplicationProcess "PAC Identity Verification Alternative (Application Process)"
E15. Stakeholder "End User Lead (Stakeholder)"
E16. BusinessService "Simplified Digital Identity Validation (SDIV) (Business Service)"
E17. Grouping "REQUIREMENTS VALIDATION"
E18. Stakeholder "Implementation Team Lead (Stakeholder)"
E19. Stakeholder "Domain Subject Matter Expert (Stakeholder)"
E20. Stakeholder "Canada Student Loan Program (Stakeholder)" (di dalam E17)
E21. Stakeholder "Innovation, Information and Technology Branch (IITB) (Stakeholder)" (di dalam E17)
E22. ApplicationInterface "New Service Provider Identity Verification Process (Application Interface)"
E23. ApplicationService "Canada Student Loan Program (Application Service)"
E24. ApplicationInterface "National Student Loan Services Centre (NSLSC) Portal (Application Interface)"
E25. Stakeholder "Project Manager (Stakeholder)"
E26. Stakeholder "National Student Loans Centre (NSLC) (Stakeholder)" (di dalam E17)
E27. Stakeholder "Enterprise Identity Services (EIS) (Stakeholder)" (di dalam E17)
E28. Stakeholder "Business Analyst (Stakeholder)"
E29. Stakeholder "Privacy Management Division (PMD) (Stakeholder)" (di dalam E17)
E30. Stakeholder "Registration and Authentication (R&A) (Stakeholder)" (di dalam E17)
E31. Goal "Provide New Credential Substitution Option To Use SDIV (Goal)"
E32. Outcome "Provide Identity Verification Alternative to Personal Access Code (PAC) Process (Outcome)"
E33. Requirement "Real-Time Identity Validation of Client (Requirement)"
E34. Goal "Regain National Student Loan Services Centre (NSLSC) Portal Access (Goal)" (di dalam E31)
E35. Goal "New Profile Creation (Goal)" (di dalam E31)
E36. Stakeholder "Legal Services Unit (LSU) (Stakeholder)" (di dalam E17)
E37. Stakeholder "Public Affairs and Stakeholder Relations Branch (PASRB) (Stakeholder)" (di dalam E17)
E38. Requirement "Reduce Personal Access Code (PAC) Reliance (Requirement)"
E39. Stakeholder "Chief Financial Officer Branch (CFOB) (Stakeholder)" (di dalam E17)
E40. Stakeholder "Shared Services Canada (SSC) (Stakeholder)" (di dalam E17)
E41. Assessment "Account Access Issues (Assessment)"
E42. Constraint "Interoperate With Enterprise Cyber Authentication Solution (ECAS) (Constraint)"
E43. Assessment "Increased Account Lock-Outs (Assessment)" (di dalam E41)
E44. Assessment "Master Student Financial Assistance Agreement (MSFAA) Constrained To Single-Use Activation (Assessment)" (di dalam E41)
E45. Assessment "PAC Method For Identity Verification Capability Unavailable to NSLSC (Assessment)" (di dalam E41)
E46. Contract "Master Student Financial Assistance Agreement (MSFAA) (Contract)"
E47. Assessment "Account Access Issues Consequences (Assessment)"
E48. Assessment "Negatively Affected Reputation (Assessment)" (di dalam E47)
E49. Assessment "Client Inability to Access Services (Assessment)" (di dalam E47)
E50. Assessment "Increased Call Volume (Assessment)" (di dalam E47)

Hubungan:
R1. Association dari E4 ke E13
R2. Association dari E4 ke E12
R3. Association dari E2 ke E13
R4. Realization dari E14 ke E13
R5. Serving dari E22 ke E14
R6. Realization dari E22 ke E32
R7. Association dari E12 ke E23
R8. Association dari E23 ke E3
R9. Realization dari E23 ke E31
R10. Realization dari E23 ke E32
R11. Influence dari E41 ke E47
