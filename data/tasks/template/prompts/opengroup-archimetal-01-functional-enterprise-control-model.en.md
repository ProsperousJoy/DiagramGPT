Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 42 elements and 38 relationships.
Title: 01. Functional enterprise-control model

Elements:
E1. Container "Level 4: Business Planning and Logistics"
E2. BusinessFunction "Enterprise: Research, Development & Engineering"
E3. BusinessFunction "Enterprise: Procurement" (inside E1)
E4. BusinessFunction "Enterprise: Maintenance Management" (inside E1)
E5. BusinessFunction "Enterprise: Production Scheduling (Global)" (inside E1)
E6. BusinessFunction "Enterprise: Marketing & Sales"
E7. BusinessFunction "Enterprise: Customer Service"
E8. BusinessFunction "Enterprise: Quality Assurance" (inside E1)
E9. BusinessFunction "Enterprise: Material and Energy Control" (inside E1)
E10. BusinessFunction "Enterprise: Product Inventory Control" (inside E1)
E11. BusinessFunction "Enterprise: Order Processing" (inside E1)
E12. BusinessFunction "Enterprise: Product Cost Accounting" (inside E1)
E13. BusinessFunction "Enterprise: Product Shipping Admin" (inside E1)
E14. ApplicationFunction "Enterprise: Research, Development & Engineering"
E15. ApplicationFunction "Enterprise: Marketing & Sales"
E16. ApplicationFunction "Enterprise: Customer Service"
E17. ApplicationFunction "Enterprise: Quality Assurance"
E18. ApplicationFunction "Enterprise: Maintenance Management"
E19. ApplicationFunction "Enterprise: Procurement"
E20. ApplicationFunction "Enterprise: Material and Energy Control"
E21. ApplicationFunction "Enterprise: Product Inventory Control"
E22. ApplicationFunction "Enterprise: Production Scheduling (Global)"
E23. ApplicationFunction "Enterprise: Order Processing"
E24. ApplicationFunction "Enterprise: Product Cost Accounting"
E25. ApplicationFunction "Enterprise: Product Shipping Admin"
E26. Label "Based on ISA-95 Part 1: Figure 3, Page 19, Figure 5, Page 26"
E27. ApplicationService "Enterprise application integration"
E28. ApplicationInterface "Enterprise-control application interface"
E29. ApplicationService "Control application Integration"
E30. Container "Level 3: Manufacturing Operations & Control"
E31. ApplicationFunction "Control: Maintenance Management" (inside E30)
E32. ApplicationFunction "Control: Material and Energy Control" (inside E30)
E33. ApplicationFunction "Control: Production Control" (inside E30)
E34. ApplicationFunction "Control: Production Scheduling (Local)" (inside E30)
E35. ApplicationFunction "Control: quality assurance" (inside E30)
E36. ApplicationFunction "Control: Product Inventory Control" (inside E30)
E37. BusinessFunction "Control: Maintenance Management"
E38. BusinessFunction "Control: Material and Energy Control"
E39. BusinessFunction "Control: Production Control"
E40. BusinessFunction "Control: Product Inventory Control"
E41. BusinessFunction "Control: Production Scheduling (Local)"
E42. BusinessFunction "Control: quality assurance"

Relationships:
R1. Serving from E27 to E17
R2. Serving from E27 to E18
R3. Serving from E27 to E20
R4. Serving from E27 to E22
R5. Serving from E27 to E23
R6. Serving from E27 to E24
R7. Serving from E27 to E25
R8. Serving from E27 to E21
R9. Serving from E27 to E16
R10. Serving from E27 to E15
R11. Serving from E27 to E14
R12. Serving from E27 to E19
R13. Serving from E29 to E35
R14. Serving from E29 to E31
R15. Serving from E29 to E32
R16. Serving from E29 to E33
R17. Serving from E29 to E36
R18. Serving from E29 to E34
R19. Serving from E28 to E27
R20. Serving from E28 to E29
R21. Serving from E35 to E42
R22. Serving from E31 to E37
R23. Serving from E32 to E38
R24. Serving from E33 to E39
R25. Serving from E36 to E40
R26. Serving from E34 to E41
R27. Serving from E14 to E2
R28. Serving from E15 to E6
R29. Serving from E16 to E7
R30. Serving from E25 to E13
R31. Serving from E17 to E8
R32. Serving from E18 to E4
R33. Serving from E19 to E3
R34. Serving from E20 to E9
R35. Serving from E21 to E10
R36. Serving from E22 to E5
R37. Serving from E23 to E11
R38. Serving from E24 to E12
