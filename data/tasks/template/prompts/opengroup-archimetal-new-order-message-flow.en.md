Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 18 relationships.
Title: New Order Message Flow

Elements:
E1. Label "Scenario: Large, urgent customer order triggers production schedule change"
E2. DataObject "Verb: CONFIRM"
E3. DataObject "Production schedule revision confirmation" (inside E2)
E4. BusinessObject "Order Status"
E5. BusinessObject "Schedule Confirmation (Global)"
E6. BusinessObject "Schedule Confirmation (Local)"
E7. BusinessObject "Production Confirmation"
E8. BusinessFunction "Enterprise: Marketing & Sales"
E9. BusinessFunction "Enterprise: Order Processing"
E10. BusinessFunction "Enterprise: Production Scheduling (Global)"
E11. BusinessFunction "Control: Production Scheduling (Local)"
E12. BusinessFunction "Control: Production Control"
E13. BusinessObject "Order"
E14. BusinessObject "Production Requirement"
E15. BusinessObject "Production Schedule Update (Site/Area-Specific)"
E16. BusinessObject "Production Schedule (Cell/Unit/Line-Specific)"
E17. DataObject "Verb: SYNC CHANGE"
E18. DataObject "Production schedule revision" (inside E17)

Relationships:
R1. Access with accessType=Read from E12 to E16
R2. Access with accessType=Write from E12 to E7
R3. Access with accessType=Write from E11 to E16
R4. Access with accessType=Read from E11 to E15
R5. Access with accessType=Write from E11 to E6
R6. Access with accessType=Read from E11 to E7
R7. Access with accessType=Write from E8 to E13
R8. Access with accessType=Read from E8 to E4
R9. Access with accessType=Read from E9 to E13
R10. Access with accessType=Write from E9 to E14
R11. Access with accessType=Write from E9 to E4
R12. Access with accessType=Read from E9 to E5
R13. Access with accessType=Access from E10 to E15
R14. Access with accessType=Read from E10 to E14
R15. Access with accessType=Write from E10 to E5
R16. Access with accessType=Read from E10 to E6
R17. Realization from E17 to E15
R18. Realization from E2 to E6
