Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 79 elemen dan 25 hubungan.
Judul: CoMPAS Realization

Elemen:
E1. BusinessFunction "Configuration management"
E2. BusinessFunction "Generating single line diagram (digram layout)"
E3. BusinessFunction "Make System Configuration" (di dalam E1)
E4. BusinessFunction "Edit system configuration" (di dalam E1)
E5. BusinessFunction "Store system configuration" (di dalam E1)
E6. BusinessFunction "Validate" (di dalam E1)
E7. BusinessFunction "Make specification" (di dalam E1)
E8. BusinessFunction "Compare Configuration" (di dalam E1)
E9. BusinessFunction "Make System Configuration" (di dalam E3)
E10. BusinessFunction "Make IED configuration" (di dalam E3)
E11. BusinessFunction "Edit system configuration" (di dalam E4)
E12. BusinessFunction "Edit IED configuration" (di dalam E4)
E13. BusinessFunction "Grid planning import" (di dalam E4)
E14. BusinessFunction "Store system configuration" (di dalam E5)
E15. BusinessFunction "Store IED Configuration" (di dalam E5)
E16. BusinessFunction "Version Management" (di dalam E5)
E17. Grouping "Edit Functions"
E18. ApplicationFunction "CoMPAS version"
E19. ApplicationFunction "(Standard) Menu Entry Functions"
E20. ApplicationFunction "Subscriber Update" (di dalam E17)
E21. ApplicationFunction "Locamation VMU" (di dalam E17)
E22. ApplicationFunction "Subscriber Later Binding (SMV)" (di dalam E17)
E23. ApplicationFunction "Subscriber Later Binding (GOOSE)" (di dalam E17)
E24. ApplicationFunction "Open Project" (di dalam E19)
E25. ApplicationFunction "Save Functions" (di dalam E19)
E26. ApplicationFunction "Log functions" (di dalam E19)
E27. Grouping "Validation Functions"
E28. ApplicationFunction "Save Project" (di dalam E25)
E29. ApplicationFunction "View Log" (di dalam E26)
E30. ApplicationFunction "Subscriber Message Binding (SMV)" (di dalam E17)
E31. ApplicationFunction "Subscriber Message Binding (GOOSE)" (di dalam E17)
E32. ApplicationFunction "Validate using OCL" (di dalam E27)
E33. ApplicationFunction "Export IED Params" (di dalam E27)
E34. ApplicationFunction "Update Substation" (di dalam E17)
E35. ApplicationFunction "Edit IED" (di dalam E17)
E36. ApplicationFunction "New Project" (di dalam E19)
E37. ApplicationFunction "Save project as" (di dalam E25)
E38. ApplicationFunction "View diagnostics" (di dalam E26)
E39. ApplicationFunction "Create Virtual IED"
E40. ApplicationFunction "Retrieve SCL Data"
E41. ApplicationFunction "Validate Schema" (di dalam E27)
E42. ApplicationFunction "Export Communication Sections" (di dalam E27)
E43. ApplicationFunction "Subscriber Data Binding (SMV)" (di dalam E17)
E44. ApplicationFunction "Subscriber Data Binding (GOOSE)" (di dalam E17)
E45. ApplicationFunction "Import IEDs"
E46. ApplicationFunction "Templates"
E47. ApplicationFunction "Update desc (SEL)" (di dalam E17)
E48. ApplicationFunction "Single Line Diagram" (di dalam E17)
E49. ApplicationFunction "Import from API" (di dalam E19)
E50. ApplicationFunction "Save as version" (di dalam E25)
E51. ApplicationFunction "CoMPAS Settings" (di dalam E19)
E52. ApplicationFunction "Validate Templates" (di dalam E27)
E53. ApplicationFunction "104 address to 61850 SCL Editor" (di dalam E17)
E54. ApplicationFunction "Merge project" (di dalam E17)
E55. ApplicationFunction "Edit Substation" (di dalam E17)
E56. ApplicationFunction "Publisher" (di dalam E17)
E57. ApplicationFunction "Store SCL Data"
E58. ApplicationFunction "Compare IED"
E59. ApplicationFunction "Project from CIM" (di dalam E19)
E60. ApplicationFunction "Help" (di dalam E19)
E61. ApplicationFunction "Settings" (di dalam E19)
E62. ApplicationFunction "CIM CGMES-EQ to 61850 SCL"
E63. ApplicationFunction "Communication Editing" (di dalam E17)
E64. ApplicationFunction "CleanUp" (di dalam E17)
E65. ApplicationFunction "Update desc. (ABB)" (di dalam E17)
E66. TechnologyCollaboration "PowSyBL"
E67. ApplicationFunction "Auto Align SLD (Single Line Diagram)"
E68. ApplicationFunction "CoMPAS for Siemens SITIPE"
E69. ApplicationFunction "Retreieve SITPE bay typicals"
E70. DataObject "CIM CGMES-EQ specifications"
E71. DataObject "IEC 61850 Specification"
E72. TechnologyCollaboration "SCL CMDB"
E73. ApplicationComponent "CoMPAS"
E74. ApplicationComponent "CoMPAS OpenSCD Component" (di dalam E73)
E75. ApplicationComponent "CoMPAS sitipe Service" (di dalam E73)
E76. ApplicationComponent "CoMPAS SCL Validator" (di dalam E73)
E77. ApplicationComponent "SCL Data Service Component" (di dalam E73)
E78. ApplicationComponent "SCL Auto Aligner" (di dalam E73)
E79. ApplicationComponent "CIM mapper" (di dalam E73)

Hubungan:
R1. Serving dari E17 ke E4
R2. Realization dari E73 ke E17
R3. Realization dari E75 ke E69
R4. Realization dari E75 ke E68
R5. Realization dari E76 ke E27
R6. Access dengan accessType=Read dari E79 ke E70
R7. Access dengan accessType=Read dari E79 ke E71
R8. Realization dari E79 ke E62
R9. Realization dari E74 ke E19
R10. Realization dari E77 ke E40
R11. Realization dari E77 ke E57
R12. Realization dari E78 ke E67
R13. Serving dari E19 ke E1
R14. Composition dari E59 ke E62
R15. Serving dari E45 ke E4
R16. Serving dari E45 ke E3
R17. Serving dari E58 ke E8
R18. Serving dari E67 ke E2
R19. Serving dari E40 ke E1
R20. Serving dari E57 ke E1
R21. Serving dari E46 ke E4
R22. Serving dari E46 ke E3
R23. Serving dari E18 ke E16
R24. Serving dari E39 ke E7
R25. Serving dari E27 ke E6
