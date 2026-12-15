Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 10 relationships.
Title: Salesforce Application Landscape Modelling Pattern

Elements:
E1. Label (no label)
E2. Label (no label)
E3. Capability "Business Capability 1"
E4. Capability "Business Capability 2"
E5. Location "Market 1"
E6. ApplicationComponent "Sales Connect"
E7. ApplicationComponent "Service Connect"
E8. ApplicationComponent "SF App1" (inside E7)
E9. Location "Market 2"
E10. ApplicationComponent "SF App2" (inside E7)
E11. Node "SF-Org-Americas"
E12. Node "SF-Org-Europe"

Relationships:
R1. Serving from E11 to E6
R2. Serving from E11 to E7
R3. Serving from E12 to E7
R4. Serving from E6 to E9
R5. Serving from E7 to E9
R6. Serving from E8 to E9
R7. Serving from E8 to E5
R8. Realization from E8 to E3
R9. Serving from E10 to E9
R10. Realization from E10 to E4
