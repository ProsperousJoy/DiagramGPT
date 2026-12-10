Draw the following UML diagram in UML XMI. It has 25 elements and 19 relationships.
Title: Execution

Elements:
E1. Class "Execution"
E2. Class "Log"
E3. Class "ExperimentalResult"
E4. Class "ResultsFile"
E5. Class "DataMapping"
E6. Class "ColumnBasedDataMapping"
E7. Class "FileFormat"
E8. Class "CSV"
E9. Class "Excel"
E10. Class "PlainText"
E11. Enumeration "ColumnConstants"
E12. EnumerationLiteral "ExperimentalSubjectId" (inside E11)
E13. EnumerationLiteral "Ignore" (inside E11)
E14. EnumerationLiteral "ExperimentalGroupId" (inside E11)
E15. EnumerationLiteral "Timestamp" (inside E11)
E16. Class "ColumnMapper"
E17. Class "Variable"
E18. Class "ToVariable"
E19. Class "ToConstant"
E20. Class "AnalysisResult"
E21. Class "LogLine"
E22. Class "ExperimentalSetting"
E23. Class "File"
E24. Class "ComplexLog"
E25. Class "SimpleLog"

Relationships:
R1. Association with aggregation=composite from E1 to E2 "execution_log_1"
R2. Association with aggregation=composite from E1 to E3 "execution_experimentalResult_1"
R3. Generalization from E4 to E3
R4. Association with aggregation=composite from E4 to E5 "sresultsFile_variableMapping_1"
R5. Generalization from E6 to E5
R6. Association with aggregation=composite from E4 to E7 "resultsFile_fileFormat_1"
R7. Generalization from E8 to E7
R8. Generalization from E9 to E7
R9. Generalization from E10 to E7
R10. Association from E19 to E11 "toConstant_columnConstants_1"
R11. Association from E18 to E17 "toVariable_variable_1"
R12. Generalization from E18 to E16
R13. Generalization from E19 to E16
R14. Association with aggregation=composite from E24 to E21 "log_logLine_1"
R15. Association with aggregation=composite from E1 to E20 "execution_analysisResult_1"
R16. Association with aggregation=composite from E1 to E22 "execution_experimentalSetting_1"
R17. Association with aggregation=composite from E4 to E23
R18. Generalization from E25 to E2
R19. Generalization from E24 to E2
