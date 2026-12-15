Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 12 relationships.
Title: Architecture Overview: As Is

Elements:
E1. BusinessActor "Brokers"
E2. BusinessActor "Clients"
E3. Label "6 pages of data that is sent to portal."
E4. Label "Clients fill out portal page and brokers call client back to complete quote."
E5. TechnologyService "Existing Portal"
E6. BusinessActor "Customer Service"
E7. ApplicationFunction "3rd Party Data Sources"
E8. Label "* Policy * Billing * Claims * Distribution * Business Intelligence * CRM * Reinsurance"
E9. ApplicationFunction "AS400"
E10. Label "Need more information about AS400 capabilities, 3rd party data sources and data flow paths."

Relationships:
R1. Serving from E1 to E5
R2. Serving from E5 to E9
R3. Serving from E5 to E7
R4. Serving from E2 to E5
R5. Line from E9 to E8
R6. Serving from E9 to E7
R7. Serving from E9 to E1
R8. Line from E9 to E10
R9. Serving from E6 to E9
R10. Line from E7 to E10
R11. Line from E3 to E1
R12. Line from E4 to E2
