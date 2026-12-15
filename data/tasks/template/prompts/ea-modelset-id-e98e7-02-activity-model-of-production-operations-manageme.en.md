Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 19 relationships.
Title: 02. Activity model of production operations management

Elements:
E1. Label "Activity Model of Production Operations Management"
E2. BusinessObject "Production Capability"
E3. BusinessObject "Production Schedule"
E4. BusinessObject "Production Performance"
E5. BusinessObject "Product Definition"
E6. Label "Based on part 3 Figure 9 page 30. Specific relationships to elements of functional enterprise-control model in part 1 is not clear"
E7. BusinessFunction "Detailed production scheduling"
E8. BusinessFunction "Production resource management"
E9. BusinessFunction "Production tracking"
E10. BusinessFunction "Production dispatching"
E11. BusinessFunction "Production performance analysis"
E12. BusinessFunction "Product definition management"
E13. BusinessFunction "Production data collection"
E14. BusinessFunction "Production execution management"
E15. BusinessFunction "Level 0-2 functions"

Relationships:
R1. Flow from E15 to E13 "Equipment and process specific data"
R2. Flow from E15 to E14 "Operational responses"
R3. Flow from E8 to E7
R4. Access with accessType=Write from E8 to E2
R5. Flow from E8 to E10
R6. Access with accessType=Read from E7 to E3
R7. Flow from E7 to E9
R8. Flow from E9 to E11
R9. Access with accessType=Write from E9 to E4
R10. Flow from E9 to E10
R11. Flow from E10 to E14
R12. Flow from E12 to E14
R13. Access with accessType=Write from E12 to E5
R14. Flow from E12 to E15 "Equipment and process specific production rules"
R15. Flow from E12 to E10
R16. Flow from E13 to E10
R17. Flow from E13 to E9
R18. Flow from E14 to E13
R19. Flow from E14 to E15 "Operational commands"
