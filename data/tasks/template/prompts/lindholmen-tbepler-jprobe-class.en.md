Draw the following UML diagram in UML XMI. It has 119 elements and 35 relationships.
Title: Class

Elements:
E1. Class "JProbe"
E2. Interface "JProbeCore"
E3. Package "Felix"
E4. Class "Launcher"
E5. Operation "main" (inside E4)
E6. Class "Configuration"
E7. Class "DataManager"
E8. Class "FunctionManager"
E9. Interface "CoreListener"
E10. Operation "update" (inside E9)
E11. Class "CoreEvent"
E12. Operation "getType" (inside E11)
E13. Operation "getSource" (inside E11)
E14. Operation "getData" (inside E11)
E15. Operation "getFunction" (inside E11)
E16. Class "CoreManager"
E17. Operation "notifyListeners" (inside E16)
E18. Operation "addListener" (inside E16)
E19. Operation "removeListener" (inside E16)
E20. Enumeration "Type" (inside E11)
E21. EnumerationLiteral "DATA_ADDED" (inside E20)
E22. EnumerationLiteral "DATA_REMOVED" (inside E20)
E23. EnumerationLiteral "DATA_RENAMED" (inside E20)
E24. EnumerationLiteral "FUNCTION_ADDED" (inside E20)
E25. EnumerationLiteral "FUNCTION_REMOVED" (inside E20)
E26. Interface "Data"
E27. Operation "asTable" (inside E26)
E28. Operation "getValue" (inside E26)
E29. Operation "isModifiable" (inside E26)
E30. Operation "setValue" (inside E26)
E31. Operation "addListener" (inside E26)
E32. Operation "removeListener" (inside E26)
E33. Interface "DataField"
E34. Operation "asString" (inside E33)
E35. Operation "parseString" (inside E33)
E36. Operation "isValid" (inside E33)
E37. Operation "getValidCharacters" (inside E33)
E38. Class "IntegerField"
E39. Operation "asInt" (inside E38)
E40. Operation "getMax" (inside E38)
E41. Operation "getMin" (inside E38)
E42. Operation "getIncrement" (inside E38)
E43. Operation "isValid" (inside E38)
E44. Operation "parseInt" (inside E38)
E45. Class "DecimalField"
E46. Operation "asDouble" (inside E45)
E47. Operation "getMax" (inside E45)
E48. Operation "getMin" (inside E45)
E49. Operation "getIncrement" (inside E45)
E50. Operation "isValid" (inside E45)
E51. Operation "parseDouble" (inside E45)
E52. Interface "FunctionPrototype"
E53. Operation "getName" (inside E52)
E54. Operation "getDescription" (inside E52)
E55. Operation "newFunction" (inside E52)
E56. Interface "Function"
E57. Operation "getDescription" (inside E56)
E58. Operation "getDataArgs" (inside E56)
E59. Operation "getDataFieldArgs" (inside E56)
E60. Operation "run" (inside E56)
E61. Operation "isProgressTrackable" (inside E56)
E62. Operation "addProgressListener" (inside E56)
E63. Operation "removeProgressListener" (inside E56)
E64. Operation "getProgressMax" (inside E56)
E65. Operation "getCurrentProgress" (inside E56)
E66. Interface "Argument"
E67. Operation "getName" (inside E66)
E68. Operation "getDescription" (inside E66)
E69. Operation "isOptional" (inside E66)
E70. Interface "DataArgument"
E71. Operation "setValue" (inside E70)
E72. Operation "getType" (inside E70)
E73. Interface "DataFieldArgument"
E74. Operation "setValue" (inside E73)
E75. Operation "getType" (inside E73)
E76. Interface "ProgressListener"
E77. Operation "update" (inside E76)
E78. Class "ProgressEvent"
E79. Operation "getType" (inside E78)
E80. Operation "getSource" (inside E78)
E81. Enumeration "Type" (inside E78)
E82. EnumerationLiteral "UPDATE" (inside E81)
E83. EnumerationLiteral "CANCELED" (inside E81)
E84. EnumerationLiteral "DONE" (inside E81)
E85. Class "ErrorHandler"
E86. Operation "getInstance" (inside E85)
E87. Operation "handleException" (inside E85)
E88. Operation "addErrorManager" (inside E85)
E89. Operation "removeErrorManager" (inside E85)
E90. Operation "setLog" (inside E85)
E91. Interface "ErrorManager"
E92. Operation "handleException" (inside E91)
E93. Class "BasicLog"
E94. Operation "write" (inside E93)
E95. Class "Log"
E96. Operation "getInstance" (inside E95)
E97. Operation "initialize" (inside E95)
E98. Operation "write" (inside E95)
E99. Class "Debug"
E100. Operation "getDebugLevel" (inside E99)
E101. Operation "setDebugLevel" (inside E99)
E102. Enumeration "DebugLevel" (inside E99)
E103. EnumerationLiteral "FULL" (inside E102)
E104. EnumerationLiteral "LOG" (inside E102)
E105. EnumerationLiteral "OFF" (inside E102)
E106. Class "DataEvent"
E107. Operation "getType" (inside E106)
E108. Operation "getSource" (inside E106)
E109. Operation "getModified" (inside E106)
E110. Operation "getRow" (inside E106)
E111. Operation "getCol" (inside E106)
E112. Enumeration "Type" (inside E106)
E113. EnumerationLiteral "FIELD_UPDATED" (inside E112)
E114. EnumerationLiteral "ROW_INSERTED" (inside E112)
E115. EnumerationLiteral "ROW_DELETED" (inside E112)
E116. EnumerationLiteral "COLUMN_INSERTED" (inside E112)
E117. EnumerationLiteral "COLUMN_DELETED" (inside E112)
E118. Interface "DataListener"
E119. Operation "update" (inside E118)

Relationships:
R1. InterfaceRealization from E1 to E2 "InterfaceRealization1"
R2. Usage from E1 to E3 "Initializes"
R3. Usage from E3 to E2 "provides access to"
R4. Usage from E4 to E1 "creates"
R5. Usage from E1 to E6 "Initializes using"
R6. Usage from E4 to E6 "creates"
R7. Usage from E1 to E8 "delegates"
R8. Usage from E1 to E7 "delegates"
R9. Usage from E9 to E11 "receives"
R10. Realization from E7 to E16 "extends"
R11. Realization from E8 to E16 "extends"
R12. Usage from E16 to E9 "notifies"
R13. Usage from E16 to E11 "broadcasts"
R14. Usage from E7 to E11 "generates"
R15. Usage from E8 to E11 "generates"
R16. Realization from E45 to E33 "implements"
R17. Realization from E38 to E33 "implements"
R18. Usage from E26 to E33 "returns"
R19. Usage from E7 to E26 "stores"
R20. Usage from E52 to E56 "generates"
R21. Usage from E8 to E52 "contains"
R22. Usage from E8 to E56 "provides access to"
R23. Usage from E56 to E73 "specifies and reads"
R24. Usage from E56 to E70 "specifies and reads"
R25. Dependency from E70 to E66 "extends"
R26. Dependency from E73 to E66 "extends"
R27. Usage from E76 to E78 "receives"
R28. Usage from E56 to E78 "generates"
R29. Usage from E56 to E76 "notifies"
R30. Usage from E85 to E91 "delegates to"
R31. Usage from E85 to E93 "writes using"
R32. Usage from E95 to E93 "writes using"
R33. Usage from E26 to E106 "generates"
R34. Usage from E26 to E118 "notifies"
R35. Usage from E118 to E106 "receives"
