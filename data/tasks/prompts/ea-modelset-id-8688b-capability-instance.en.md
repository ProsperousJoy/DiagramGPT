Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 6 relationships.
Title: Capability Instance

Elements:
E1. Label (no label)
E2. Label (no label)
E3. DataObject "Data Subject Area"
E4. Capability "Business Capability"
E5. BusinessProcess "Business Process"
E6. Capability "Business Capability Instance"
E7. BusinessRole "Organizaitonal Function"
E8. ValueStream "Value Stream Stage"
E9. ApplicationFunction "Application Function"

Relationships:
R1. Specialization from E6 to E4 "contextualises"
R2. Serving from E6 to E8 "accomplishes"
R3. Realization from E3 to E6 "contextualises"
R4. Realization from E5 to E6 "contextualises"
R5. Realization from E7 to E6 "contextualises"
R6. Realization from E9 to E6 "contextualises"
