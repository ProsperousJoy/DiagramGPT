Draw the following UML diagram in UML XMI. It has 24 elements and 19 relationships.
Title: Execution4Paper

Elements:
E1. Class "Execution"
E2. Class "Log"
E3. Class "ExperimentalResult"
E4. Class "ResultsFile"
E5. Class "DataMapping"
E6. Class "ColumnBasedDataMapping"
E7. Class "FileFormat"
E8. Class "PlainText"
E9. Enumeration "ColumnConstants"
E10. EnumerationLiteral "ExperimentalSubjectId" (inside E9)
E11. EnumerationLiteral "Ignore" (inside E9)
E12. EnumerationLiteral "ExperimentalGroupId" (inside E9)
E13. EnumerationLiteral "Timestamp" (inside E9)
E14. Class "ColumnMapper"
E15. Class "Variable"
E16. Class "ToVariable"
E17. Class "ToConstant"
E18. Class "AnalysisResult"
E19. Class "LogLine"
E20. Class "ExperimentalSetting"
E21. Class "File"
E22. Class "ComplexLog"
E23. Class "SimpleLog"
E24. Class "Excel"

Relationships:
R1. Association with aggregation=composite from E1 to E2 "execution_log_1"
R2. Association with aggregation=composite from E1 to E3 "execution_experimentalResult_1"
R3. Generalization from E4 to E3
R4. Association with aggregation=composite from E4 to E5 "sresultsFile_variableMapping_1"
R5. Generalization from E6 to E5
R6. Association with aggregation=composite from E4 to E7 "resultsFile_fileFormat_1"
R7. Generalization from E8 to E7
R8. Association with aggregation=composite from E6 to E14 "byColumnIndex_columnIndexToVariable_1"
R9. Association from E17 to E9 "toConstant_columnConstants_1"
R10. Association from E16 to E15 "toVariable_variable_1"
R11. Generalization from E16 to E14
R12. Generalization from E17 to E14
R13. Association with aggregation=composite from E22 to E19 "log_logLine_1"
R14. Association with aggregation=composite from E1 to E18 "execution_analysisResult_1"
R15. Association with aggregation=composite from E4 to E21
R16. Generalization from E23 to E2
R17. Generalization from E22 to E2
R18. Association with aggregation=composite from E1 to E20 "execution_experimentalSetting_1"
R19. Generalization from E24 to E7
