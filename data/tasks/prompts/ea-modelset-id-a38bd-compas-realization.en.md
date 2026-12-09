Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 79 elements and 25 relationships.
Title: CoMPAS Realization

Elements:
E1. BusinessFunction "Configuration management"
E2. BusinessFunction "Generating single line diagram (digram layout)"
E3. BusinessFunction "Make System Configuration" (inside E1)
E4. BusinessFunction "Edit system configuration" (inside E1)
E5. BusinessFunction "Store system configuration" (inside E1)
E6. BusinessFunction "Validate" (inside E1)
E7. BusinessFunction "Make specification" (inside E1)
E8. BusinessFunction "Compare Configuration" (inside E1)
E9. BusinessFunction "Make System Configuration" (inside E3)
E10. BusinessFunction "Make IED configuration" (inside E3)
E11. BusinessFunction "Edit system configuration" (inside E4)
E12. BusinessFunction "Edit IED configuration" (inside E4)
E13. BusinessFunction "Grid planning import" (inside E4)
E14. BusinessFunction "Store system configuration" (inside E5)
E15. BusinessFunction "Store IED Configuration" (inside E5)
E16. BusinessFunction "Version Management" (inside E5)
E17. Grouping "Edit Functions"
E18. ApplicationFunction "CoMPAS version"
E19. ApplicationFunction "(Standard) Menu Entry Functions"
E20. ApplicationFunction "Subscriber Update" (inside E17)
E21. ApplicationFunction "Locamation VMU" (inside E17)
E22. ApplicationFunction "Subscriber Later Binding (SMV)" (inside E17)
E23. ApplicationFunction "Subscriber Later Binding (GOOSE)" (inside E17)
E24. ApplicationFunction "Open Project" (inside E19)
E25. ApplicationFunction "Save Functions" (inside E19)
E26. ApplicationFunction "Log functions" (inside E19)
E27. Grouping "Validation Functions"
E28. ApplicationFunction "Save Project" (inside E25)
E29. ApplicationFunction "View Log" (inside E26)
E30. ApplicationFunction "Subscriber Message Binding (SMV)" (inside E17)
E31. ApplicationFunction "Subscriber Message Binding (GOOSE)" (inside E17)
E32. ApplicationFunction "Validate using OCL" (inside E27)
E33. ApplicationFunction "Export IED Params" (inside E27)
E34. ApplicationFunction "Update Substation" (inside E17)
E35. ApplicationFunction "Edit IED" (inside E17)
E36. ApplicationFunction "New Project" (inside E19)
E37. ApplicationFunction "Save project as" (inside E25)
E38. ApplicationFunction "View diagnostics" (inside E26)
E39. ApplicationFunction "Create Virtual IED"
E40. ApplicationFunction "Retrieve SCL Data"
E41. ApplicationFunction "Validate Schema" (inside E27)
E42. ApplicationFunction "Export Communication Sections" (inside E27)
E43. ApplicationFunction "Subscriber Data Binding (SMV)" (inside E17)
E44. ApplicationFunction "Subscriber Data Binding (GOOSE)" (inside E17)
E45. ApplicationFunction "Import IEDs"
E46. ApplicationFunction "Templates"
E47. ApplicationFunction "Update desc (SEL)" (inside E17)
E48. ApplicationFunction "Single Line Diagram" (inside E17)
E49. ApplicationFunction "Import from API" (inside E19)
E50. ApplicationFunction "Save as version" (inside E25)
E51. ApplicationFunction "CoMPAS Settings" (inside E19)
E52. ApplicationFunction "Validate Templates" (inside E27)
E53. ApplicationFunction "104 address to 61850 SCL Editor" (inside E17)
E54. ApplicationFunction "Merge project" (inside E17)
E55. ApplicationFunction "Edit Substation" (inside E17)
E56. ApplicationFunction "Publisher" (inside E17)
E57. ApplicationFunction "Store SCL Data"
E58. ApplicationFunction "Compare IED"
E59. ApplicationFunction "Project from CIM" (inside E19)
E60. ApplicationFunction "Help" (inside E19)
E61. ApplicationFunction "Settings" (inside E19)
E62. ApplicationFunction "CIM CGMES-EQ to 61850 SCL"
E63. ApplicationFunction "Communication Editing" (inside E17)
E64. ApplicationFunction "CleanUp" (inside E17)
E65. ApplicationFunction "Update desc. (ABB)" (inside E17)
E66. TechnologyCollaboration "PowSyBL"
E67. ApplicationFunction "Auto Align SLD (Single Line Diagram)"
E68. ApplicationFunction "CoMPAS for Siemens SITIPE"
E69. ApplicationFunction "Retreieve SITPE bay typicals"
E70. DataObject "CIM CGMES-EQ specifications"
E71. DataObject "IEC 61850 Specification"
E72. TechnologyCollaboration "SCL CMDB"
E73. ApplicationComponent "CoMPAS"
E74. ApplicationComponent "CoMPAS OpenSCD Component" (inside E73)
E75. ApplicationComponent "CoMPAS sitipe Service" (inside E73)
E76. ApplicationComponent "CoMPAS SCL Validator" (inside E73)
E77. ApplicationComponent "SCL Data Service Component" (inside E73)
E78. ApplicationComponent "SCL Auto Aligner" (inside E73)
E79. ApplicationComponent "CIM mapper" (inside E73)

Relationships:
R1. Serving from E17 to E4
R2. Realization from E73 to E17
R3. Realization from E75 to E69
R4. Realization from E75 to E68
R5. Realization from E76 to E27
R6. Access with accessType=Read from E79 to E70
R7. Access with accessType=Read from E79 to E71
R8. Realization from E79 to E62
R9. Realization from E74 to E19
R10. Realization from E77 to E40
R11. Realization from E77 to E57
R12. Realization from E78 to E67
R13. Serving from E19 to E1
R14. Composition from E59 to E62
R15. Serving from E45 to E4
R16. Serving from E45 to E3
R17. Serving from E58 to E8
R18. Serving from E67 to E2
R19. Serving from E40 to E1
R20. Serving from E57 to E1
R21. Serving from E46 to E4
R22. Serving from E46 to E3
R23. Serving from E18 to E16
R24. Serving from E39 to E7
R25. Serving from E27 to E6
