Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 71 elements and 58 relationships.
Title: Default View

Elements:
E1. BusinessProcess "IT Financial Management"
E2. BusinessProcess "Budgeting" (inside E1)
E3. BusinessFunction "Accounting" (inside E1)
E4. BusinessProcess "Charging" (inside E1)
E5. BusinessActor "Budget Admin"
E6. BusinessActor "Budget Analyst"
E7. BusinessActor "Cost Admin"
E8. BusinessActor "Budget Key Owner"
E9. BusinessActor "Budget Owner"
E10. ApplicationComponent "ServiceNow"
E11. ApplicationService "Import budget data"
E12. ApplicationInterface "Budget Console"
E13. ApplicationComponent "Financial Management"
E14. ApplicationFunction "Create Budget Targets"
E15. ApplicationFunction "Assign"
E16. ApplicationFunction "Create Manually"
E17. ApplicationFunction "Generate Budget Keys"
E18. ApplicationFunction "Generate from model"
E19. ApplicationFunction "Create Budget Model"
E20. ApplicationFunction "Create Budget Plan"
E21. ApplicationFunction "Add items to a budget plan"
E22. ApplicationFunction "Promote a budget plan"
E23. ApplicationFunction "Generate Actuals"
E24. ApplicationInterface "View expenses"
E25. ApplicationFunction "Create GL account"
E26. ApplicationInterface "Workbench"
E27. ApplicationFunction "Create Business Units"
E28. ApplicationFunction "Copy a budget plan"
E29. ApplicationFunction "Override forecast"
E30. DataObject "Fiscal Period"
E31. Artifact "Overrides"
E32. DataObject "Chart of Accounts"
E33. DataObject "Business Unit"
E34. DataObject "IT General Ledger"
E35. DataObject "GL Account"
E36. Artifact "Target Amount"
E37. Artifact "Currenc"
E38. ApplicationComponent "Service Catalog"
E39. DataObject "Budget Model"
E40. DataObject "Segments"
E41. DataObject "Budget Key"
E42. DataObject "Budget Plan"
E43. DataObject "Budget Forecast"
E44. Artifact "Inherited budget plan values"
E45. DataObject "Staged expenses"
E46. Artifact "Operating Target"
E47. Artifact "Capital Target"
E48. ApplicationComponent "Application Component"
E49. ApplicationComponent "General Ledger"
E50. DataObject "Cleansed expenses"
E51. DataObject "Department"
E52. DataObject "Company"
E53. ApplicationCollaboration "GL Data Import"
E54. Artifact "Default Model"
E55. Artifact "Project Financials"
E56. DataObject "Budget items"
E57. DataObject "Breakdowns"
E58. Artifact "Budget forecast items"
E59. ApplicationComponent "Asset Management"
E60. DataObject "Groomed expenses"
E61. ApplicationComponent "Project Management"
E62. Artifact "Actual Item Cost"
E63. ApplicationComponent "Cost Management"
E64. ApplicationService "Use the budget variance report"
E65. DataObject "Cost Model"
E66. Artifact "Account Number"
E67. DataObject "Budget Actuals"
E68. ApplicationComponent "Allocation Engine"
E69. ApplicationService "Financial Reports and Dashboards"
E70. Artifact "Budget Variance report"
E71. Artifact "Account Code Expenses"

Relationships:
R1. Access with accessType=Write from E53 to E45
R2. Access with accessType=Write from E53 to E50
R3. Access with accessType=Write from E53 to E60
R4. Aggregation from E34 to E35
R5. Association from E19 to E39
R6. Serving from E19 to E5
R7. Access with accessType=Read from E19 to E40 "Select"
R8. Access with accessType=Write from E19 to E41 "Generates"
R9. Association from E41 to E16
R10. Association from E42 to E57
R11. Specialization from E42 to E43
R12. Aggregation from E42 to E56
R13. Association from E42 to E30 "1:1"
R14. Association from E42 to E41
R15. Association from E42 to E28
R16. Composition from E17 to E16
R17. Composition from E17 to E18
R18. Association from E15 to E9
R19. Association from E15 to E41
R20. Access with accessType=Write from E54 to E39
R21. Aggregation from E43 to E57
R22. Association from E22 to E42
R23. Serving from E22 to E5
R24. Serving from E29 to E5
R25. Realization from E44 to E43
R26. Realization from E31 to E43
R27. Serving from E31 to E29
R28. Realization from E58 to E43
R29. Flow from E20 to E21
R30. Serving from E20 to E6
R31. Serving from E20 to E5
R32. Serving from E20 to E9
R33. Association from E14 to E36
R34. Association from E14 to E46
R35. Association from E14 to E37
R36. Association from E14 to E47
R37. Association from E56 to E48
R38. Association from E56 to E59
R39. Association from E56 to E61
R40. Realization from E62 to E56
R41. Association from E38 to E42 "Product Catalog Items"
R42. Serving from E21 to E5
R43. Association from E21 to E42
R44. Association from E25 to E35
R45. Serving from E25 to E7
R46. Access with accessType=Write from E24 to E34
R47. Serving from E24 to E7
R48. Aggregation from E33 to E51 "1:n"
R49. Association from E33 to E52
R50. Serving from E27 to E7
R51. Association from E27 to E33
R52. Association from E32 to E33
R53. Association from E49 to E53
R54. Serving from E16 to E5
R55. Serving from E18 to E5
R56. Access with accessType=Write from E18 to E39
R57. Association from E18 to E41
R58. Serving from E18 to E19
