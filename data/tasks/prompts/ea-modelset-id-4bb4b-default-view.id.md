Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 71 elemen dan 58 hubungan.
Judul: Default View

Elemen:
E1. BusinessProcess "IT Financial Management"
E2. BusinessProcess "Budgeting" (di dalam E1)
E3. BusinessFunction "Accounting" (di dalam E1)
E4. BusinessProcess "Charging" (di dalam E1)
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

Hubungan:
R1. Access dengan accessType=Write dari E53 ke E45
R2. Access dengan accessType=Write dari E53 ke E50
R3. Access dengan accessType=Write dari E53 ke E60
R4. Aggregation dari E34 ke E35
R5. Association dari E19 ke E39
R6. Serving dari E19 ke E5
R7. Access dengan accessType=Read dari E19 ke E40 "Select"
R8. Access dengan accessType=Write dari E19 ke E41 "Generates"
R9. Association dari E41 ke E16
R10. Association dari E42 ke E57
R11. Specialization dari E42 ke E43
R12. Aggregation dari E42 ke E56
R13. Association dari E42 ke E30 "1:1"
R14. Association dari E42 ke E41
R15. Association dari E42 ke E28
R16. Composition dari E17 ke E16
R17. Composition dari E17 ke E18
R18. Association dari E15 ke E9
R19. Association dari E15 ke E41
R20. Access dengan accessType=Write dari E54 ke E39
R21. Aggregation dari E43 ke E57
R22. Association dari E22 ke E42
R23. Serving dari E22 ke E5
R24. Serving dari E29 ke E5
R25. Realization dari E44 ke E43
R26. Realization dari E31 ke E43
R27. Serving dari E31 ke E29
R28. Realization dari E58 ke E43
R29. Flow dari E20 ke E21
R30. Serving dari E20 ke E6
R31. Serving dari E20 ke E5
R32. Serving dari E20 ke E9
R33. Association dari E14 ke E36
R34. Association dari E14 ke E46
R35. Association dari E14 ke E37
R36. Association dari E14 ke E47
R37. Association dari E56 ke E48
R38. Association dari E56 ke E59
R39. Association dari E56 ke E61
R40. Realization dari E62 ke E56
R41. Association dari E38 ke E42 "Product Catalog Items"
R42. Serving dari E21 ke E5
R43. Association dari E21 ke E42
R44. Association dari E25 ke E35
R45. Serving dari E25 ke E7
R46. Access dengan accessType=Write dari E24 ke E34
R47. Serving dari E24 ke E7
R48. Aggregation dari E33 ke E51 "1:n"
R49. Association dari E33 ke E52
R50. Serving dari E27 ke E7
R51. Association dari E27 ke E33
R52. Association dari E32 ke E33
R53. Association dari E49 ke E53
R54. Serving dari E16 ke E5
R55. Serving dari E18 ke E5
R56. Access dengan accessType=Write dari E18 ke E39
R57. Association dari E18 ke E41
R58. Serving dari E18 ke E19
