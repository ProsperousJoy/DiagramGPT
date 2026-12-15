Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 6 relationships.
Title: Salesforce Application Landscape Modelling Pattern - new

Elements:
E1. Label (no label)
E2. Label (no label)
E3. BusinessFunction "Business Area a"
E4. Location "Market 1"
E5. Capability "Business Capability 1"
E6. Label "Grouping or Properties: 1. Market (already modeled) 2. Org (need new defined, can be treated as "logical location") 3. State (Used Before, Now Active, Plann to Use) 4. Served BA (already Modeled)"
E7. ApplicationComponent "Salesforce Apps in AppExchange"
E8. Capability "Business Capability 2"
E9. Label "AppExchange URL as Element Description (Documentation Field)"

Relationships:
R1. Realization from E7 to E5
R2. Realization from E7 to E8
R3. Serving from E7 to E4
R4. Line from E9 to E7
R5. Line from E6 to E7
R6. Aggregation from E4 to E3
