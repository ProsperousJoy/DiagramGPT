Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 19 hubungan.
Judul: 02. Activity model of production operations management

Elemen:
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

Hubungan:
R1. Flow dari E15 ke E13 "Equipment and process specific data"
R2. Flow dari E15 ke E14 "Operational responses"
R3. Flow dari E8 ke E7
R4. Access dengan accessType=Write dari E8 ke E2
R5. Flow dari E8 ke E10
R6. Access dengan accessType=Read dari E7 ke E3
R7. Flow dari E7 ke E9
R8. Flow dari E9 ke E11
R9. Access dengan accessType=Write dari E9 ke E4
R10. Flow dari E9 ke E10
R11. Flow dari E10 ke E14
R12. Flow dari E12 ke E14
R13. Access dengan accessType=Write dari E12 ke E5
R14. Flow dari E12 ke E15 "Equipment and process specific production rules"
R15. Flow dari E12 ke E10
R16. Flow dari E13 ke E10
R17. Flow dari E13 ke E9
R18. Flow dari E14 ke E13
R19. Flow dari E14 ke E15 "Operational commands"
