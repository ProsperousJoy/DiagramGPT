Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 22 hubungan.
Judul: Architecture Overview: To Be

Elemen:
E1. Requirement "Web Connectivity"
E2. Requirement "API Connectivity"
E3. Requirement "Web & Mobile Connectivity"
E4. BusinessActor "3rd Party"
E5. BusinessActor "Clients"
E6. BusinessActor "Brokers"
E7. Label "* Responsive Web Design * Globalization * Autoscaling due to demand"
E8. Label "* Web Analytics * Web Experience Manager"
E9. Label "Clients fill out 3 questions and quote is generated back to client."
E10. TechnologyService "3 Step Portal"
E11. BusinessActor "Customer Service"
E12. TechnologyService "Existing Portal"
E13. ApplicationFunction "Custom Application"
E14. ApplicationFunction "Business Rules"
E15. Label "* Policy * Billing * Claims * Distribution * Business Intelligence * CRM * Reinsurance"
E16. ApplicationFunction "Application Integration"
E17. ApplicationFunction "AS400"
E18. ApplicationFunction "Business Intelligence"
E19. ApplicationFunction "Workflow"
E20. Label "20 difference data sources"
E21. ApplicationFunction "3rd Party Data Sources"

Hubungan:
R1. Serving dari E6 ke E10
R2. Serving dari E6 ke E12
R3. Line dari E5 ke E9
R4. Serving dari E5 ke E10
R5. Serving dari E5 ke E12
R6. Line dari E17 ke E15
R7. Serving dari E17 ke E21
R8. Serving dari E11 ke E10
R9. Serving dari E10 ke E13
R10. Serving dari E10 ke E14
R11. Serving dari E10 ke E19
R12. Serving dari E10 ke E16
R13. Line dari E8 ke E10
R14. Serving dari E4 ke E10
R15. Association dari E2 ke E4
R16. Association dari E3 ke E5
R17. Association dari E1 ke E6
R18. Serving dari E12 ke E17
R19. Serving dari E12 ke E21
R20. Serving dari E16 ke E21
R21. Line dari E20 ke E21
R22. Line dari E7 ke E10
