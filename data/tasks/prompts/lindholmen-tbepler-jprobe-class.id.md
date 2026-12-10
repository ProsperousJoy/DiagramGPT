Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 119 elemen dan 35 hubungan.
Judul: Class

Elemen:
E1. Class "JProbe"
E2. Interface "JProbeCore"
E3. Package "Felix"
E4. Class "Launcher"
E5. Operation "main" (di dalam E4)
E6. Class "Configuration"
E7. Class "DataManager"
E8. Class "FunctionManager"
E9. Interface "CoreListener"
E10. Operation "update" (di dalam E9)
E11. Class "CoreEvent"
E12. Operation "getType" (di dalam E11)
E13. Operation "getSource" (di dalam E11)
E14. Operation "getData" (di dalam E11)
E15. Operation "getFunction" (di dalam E11)
E16. Class "CoreManager"
E17. Operation "notifyListeners" (di dalam E16)
E18. Operation "addListener" (di dalam E16)
E19. Operation "removeListener" (di dalam E16)
E20. Enumeration "Type" (di dalam E11)
E21. EnumerationLiteral "DATA_ADDED" (di dalam E20)
E22. EnumerationLiteral "DATA_REMOVED" (di dalam E20)
E23. EnumerationLiteral "DATA_RENAMED" (di dalam E20)
E24. EnumerationLiteral "FUNCTION_ADDED" (di dalam E20)
E25. EnumerationLiteral "FUNCTION_REMOVED" (di dalam E20)
E26. Interface "Data"
E27. Operation "asTable" (di dalam E26)
E28. Operation "getValue" (di dalam E26)
E29. Operation "isModifiable" (di dalam E26)
E30. Operation "setValue" (di dalam E26)
E31. Operation "addListener" (di dalam E26)
E32. Operation "removeListener" (di dalam E26)
E33. Interface "DataField"
E34. Operation "asString" (di dalam E33)
E35. Operation "parseString" (di dalam E33)
E36. Operation "isValid" (di dalam E33)
E37. Operation "getValidCharacters" (di dalam E33)
E38. Class "IntegerField"
E39. Operation "asInt" (di dalam E38)
E40. Operation "getMax" (di dalam E38)
E41. Operation "getMin" (di dalam E38)
E42. Operation "getIncrement" (di dalam E38)
E43. Operation "isValid" (di dalam E38)
E44. Operation "parseInt" (di dalam E38)
E45. Class "DecimalField"
E46. Operation "asDouble" (di dalam E45)
E47. Operation "getMax" (di dalam E45)
E48. Operation "getMin" (di dalam E45)
E49. Operation "getIncrement" (di dalam E45)
E50. Operation "isValid" (di dalam E45)
E51. Operation "parseDouble" (di dalam E45)
E52. Interface "FunctionPrototype"
E53. Operation "getName" (di dalam E52)
E54. Operation "getDescription" (di dalam E52)
E55. Operation "newFunction" (di dalam E52)
E56. Interface "Function"
E57. Operation "getDescription" (di dalam E56)
E58. Operation "getDataArgs" (di dalam E56)
E59. Operation "getDataFieldArgs" (di dalam E56)
E60. Operation "run" (di dalam E56)
E61. Operation "isProgressTrackable" (di dalam E56)
E62. Operation "addProgressListener" (di dalam E56)
E63. Operation "removeProgressListener" (di dalam E56)
E64. Operation "getProgressMax" (di dalam E56)
E65. Operation "getCurrentProgress" (di dalam E56)
E66. Interface "Argument"
E67. Operation "getName" (di dalam E66)
E68. Operation "getDescription" (di dalam E66)
E69. Operation "isOptional" (di dalam E66)
E70. Interface "DataArgument"
E71. Operation "setValue" (di dalam E70)
E72. Operation "getType" (di dalam E70)
E73. Interface "DataFieldArgument"
E74. Operation "setValue" (di dalam E73)
E75. Operation "getType" (di dalam E73)
E76. Interface "ProgressListener"
E77. Operation "update" (di dalam E76)
E78. Class "ProgressEvent"
E79. Operation "getType" (di dalam E78)
E80. Operation "getSource" (di dalam E78)
E81. Enumeration "Type" (di dalam E78)
E82. EnumerationLiteral "UPDATE" (di dalam E81)
E83. EnumerationLiteral "CANCELED" (di dalam E81)
E84. EnumerationLiteral "DONE" (di dalam E81)
E85. Class "ErrorHandler"
E86. Operation "getInstance" (di dalam E85)
E87. Operation "handleException" (di dalam E85)
E88. Operation "addErrorManager" (di dalam E85)
E89. Operation "removeErrorManager" (di dalam E85)
E90. Operation "setLog" (di dalam E85)
E91. Interface "ErrorManager"
E92. Operation "handleException" (di dalam E91)
E93. Class "BasicLog"
E94. Operation "write" (di dalam E93)
E95. Class "Log"
E96. Operation "getInstance" (di dalam E95)
E97. Operation "initialize" (di dalam E95)
E98. Operation "write" (di dalam E95)
E99. Class "Debug"
E100. Operation "getDebugLevel" (di dalam E99)
E101. Operation "setDebugLevel" (di dalam E99)
E102. Enumeration "DebugLevel" (di dalam E99)
E103. EnumerationLiteral "FULL" (di dalam E102)
E104. EnumerationLiteral "LOG" (di dalam E102)
E105. EnumerationLiteral "OFF" (di dalam E102)
E106. Class "DataEvent"
E107. Operation "getType" (di dalam E106)
E108. Operation "getSource" (di dalam E106)
E109. Operation "getModified" (di dalam E106)
E110. Operation "getRow" (di dalam E106)
E111. Operation "getCol" (di dalam E106)
E112. Enumeration "Type" (di dalam E106)
E113. EnumerationLiteral "FIELD_UPDATED" (di dalam E112)
E114. EnumerationLiteral "ROW_INSERTED" (di dalam E112)
E115. EnumerationLiteral "ROW_DELETED" (di dalam E112)
E116. EnumerationLiteral "COLUMN_INSERTED" (di dalam E112)
E117. EnumerationLiteral "COLUMN_DELETED" (di dalam E112)
E118. Interface "DataListener"
E119. Operation "update" (di dalam E118)

Hubungan:
R1. InterfaceRealization dari E1 ke E2 "InterfaceRealization1"
R2. Usage dari E1 ke E3 "Initializes"
R3. Usage dari E3 ke E2 "provides access to"
R4. Usage dari E4 ke E1 "creates"
R5. Usage dari E1 ke E6 "Initializes using"
R6. Usage dari E4 ke E6 "creates"
R7. Usage dari E1 ke E8 "delegates"
R8. Usage dari E1 ke E7 "delegates"
R9. Usage dari E9 ke E11 "receives"
R10. Realization dari E7 ke E16 "extends"
R11. Realization dari E8 ke E16 "extends"
R12. Usage dari E16 ke E9 "notifies"
R13. Usage dari E16 ke E11 "broadcasts"
R14. Usage dari E7 ke E11 "generates"
R15. Usage dari E8 ke E11 "generates"
R16. Realization dari E45 ke E33 "implements"
R17. Realization dari E38 ke E33 "implements"
R18. Usage dari E26 ke E33 "returns"
R19. Usage dari E7 ke E26 "stores"
R20. Usage dari E52 ke E56 "generates"
R21. Usage dari E8 ke E52 "contains"
R22. Usage dari E8 ke E56 "provides access to"
R23. Usage dari E56 ke E73 "specifies and reads"
R24. Usage dari E56 ke E70 "specifies and reads"
R25. Dependency dari E70 ke E66 "extends"
R26. Dependency dari E73 ke E66 "extends"
R27. Usage dari E76 ke E78 "receives"
R28. Usage dari E56 ke E78 "generates"
R29. Usage dari E56 ke E76 "notifies"
R30. Usage dari E85 ke E91 "delegates to"
R31. Usage dari E85 ke E93 "writes using"
R32. Usage dari E95 ke E93 "writes using"
R33. Usage dari E26 ke E106 "generates"
R34. Usage dari E26 ke E118 "notifies"
R35. Usage dari E118 ke E106 "receives"
