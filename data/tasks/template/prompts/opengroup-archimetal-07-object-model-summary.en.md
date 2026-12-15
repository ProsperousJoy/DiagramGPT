Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 27 relationships.
Title: 07. Object model summary

Elements:
E1. Label "Object Model Summary"
E2. Label "Based on ISA-95 Part I Figure 24, page 77 All associations can be interpreted as right-to-left "Corresponds to a..." relation"
E3. BusinessObject "Production schedule"
E4. BusinessObject "Production performance"
E5. BusinessObject "Production rule"
E6. BusinessObject "Production request"
E7. BusinessObject "Production response"
E8. BusinessObject "Production capability"
E9. BusinessObject "Process segment capability"
E10. BusinessObject "Product segment"
E11. BusinessObject "Segment requirement"
E12. BusinessObject "Segment response"
E13. DataObject "Resource segment capability"
E14. DataObject "Resource capability"
E15. DataObject "Resource specification"
E16. DataObject "Resource requirement"
E17. DataObject "Resource actual"
E18. DataObject "Resource capability property"
E19. DataObject "Resource segment capability property"
E20. DataObject "Resource specification property"
E21. DataObject "Resource requirement property"
E22. DataObject "Resource actual property"

Relationships:
R1. Aggregation from E3 to E6
R2. Aggregation from E4 to E7
R3. Aggregation from E5 to E10
R4. Aggregation from E6 to E11
R5. Aggregation from E7 to E12
R6. Association from E7 to E6
R7. Association from E10 to E9
R8. Association from E11 to E10
R9. Association from E12 to E11
R10. Aggregation from E14 to E18
R11. Realization from E14 to E8
R12. Aggregation from E13 to E19
R13. Realization from E13 to E9
R14. Association from E13 to E14
R15. Aggregation from E15 to E20
R16. Realization from E15 to E10
R17. Association from E15 to E13
R18. Aggregation from E16 to E21
R19. Realization from E16 to E11
R20. Association from E16 to E15
R21. Aggregation from E17 to E22
R22. Realization from E17 to E12
R23. Association from E17 to E16
R24. Association from E19 to E18
R25. Association from E20 to E19
R26. Association from E21 to E20
R27. Association from E22 to E21
