Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 22 relationships.
Title: Architecture Overview: To Be

Elements:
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

Relationships:
R1. Serving from E6 to E10
R2. Serving from E6 to E12
R3. Line from E5 to E9
R4. Serving from E5 to E10
R5. Serving from E5 to E12
R6. Line from E17 to E15
R7. Serving from E17 to E21
R8. Serving from E11 to E10
R9. Serving from E10 to E13
R10. Serving from E10 to E14
R11. Serving from E10 to E19
R12. Serving from E10 to E16
R13. Line from E8 to E10
R14. Serving from E4 to E10
R15. Association from E2 to E4
R16. Association from E3 to E5
R17. Association from E1 to E6
R18. Serving from E12 to E17
R19. Serving from E12 to E21
R20. Serving from E16 to E21
R21. Line from E20 to E21
R22. Line from E7 to E10
