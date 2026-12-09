Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 15 relationships.
Title: Default View

Elements:
E1. ApplicationService "Quotation entry form (Custom PHP)"
E2. ApplicationService "MES Roaster Service"
E3. Container "Microsoft 365 (Cloud Services)"
E4. Container "Custom Integration Layer"
E5. ApplicationService "MS SharePoint Online" (inside E3)
E6. ApplicationService "MS Graph API" (inside E3)
E7. ApplicationInterface "API Hub (Custom PHP)" (inside E4)
E8. ApplicationService "MS Power Apps" (inside E3)
E9. ApplicationService "MS Power Automate" (inside E3)
E10. ApplicationService "Message Queue (Azure Queue Storage)" (inside E4)
E11. DataObject "Message" (inside E4)
E12. ApplicationService "MS Planner" (inside E3)
E13. TechnologyService "Camunda: Workflow/Process Control"

Relationships:
R1. Access with accessType=ReadWrite from E13 to E11
R2. Triggering from E13 to E7
R3. Flow from E1 to E6
R4. Serving from E9 to E5
R5. Serving from E6 to E5
R6. Serving from E5 to E8
R7. Triggering from E8 to E12
R8. Triggering from E10 to E7
R9. Triggering from E10 to E13
R10. Access with accessType=ReadWrite from E10 to E11
R11. Triggering from E10 to E9
R12. Access with accessType=ReadWrite from E7 to E11
R13. Association from E7 to E2
R14. Association from E7 to E1
R15. Association from E7 to E6
