Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 13 relationships.
Title: 06. Message verbs by transaction models

Elements:
E1. DataObject "CONFIRM"
E2. DataObject "PUSH message"
E3. DataObject "PULL message"
E4. DataObject "PUBLISH message"
E5. DataObject "GET"
E6. DataObject "SHOW"
E7. DataObject "PROCESS"
E8. DataObject "SYNC ADD"
E9. DataObject "CANCEL"
E10. DataObject "ACKNOWLEDGE"
E11. DataObject "SYNC CHANGE"
E12. DataObject "SYNC DELETE"
E13. DataObject "RESPOND"
E14. DataObject "CHANGE"

Relationships:
R1. Specialization from E10 to E2
R2. Specialization from E9 to E2
R3. Specialization from E14 to E2
R4. Specialization from E1 to E3
R5. Specialization from E1 to E4
R6. Specialization from E1 to E2
R7. Specialization from E5 to E3
R8. Specialization from E7 to E2
R9. Specialization from E13 to E2
R10. Specialization from E6 to E3
R11. Specialization from E8 to E4
R12. Specialization from E11 to E4
R13. Specialization from E12 to E4
