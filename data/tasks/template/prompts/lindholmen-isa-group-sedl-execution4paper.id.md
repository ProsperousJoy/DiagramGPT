Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 24 elemen dan 19 hubungan.
Judul: Execution4Paper

Elemen:
E1. Class "Execution"
E2. Class "Log"
E3. Class "ExperimentalResult"
E4. Class "ResultsFile"
E5. Class "DataMapping"
E6. Class "ColumnBasedDataMapping"
E7. Class "FileFormat"
E8. Class "PlainText"
E9. Enumeration "ColumnConstants"
E10. EnumerationLiteral "ExperimentalSubjectId" (di dalam E9)
E11. EnumerationLiteral "Ignore" (di dalam E9)
E12. EnumerationLiteral "ExperimentalGroupId" (di dalam E9)
E13. EnumerationLiteral "Timestamp" (di dalam E9)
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

Hubungan:
R1. Association dengan aggregation=composite dari E1 ke E2 "execution_log_1"
R2. Association dengan aggregation=composite dari E1 ke E3 "execution_experimentalResult_1"
R3. Generalization dari E4 ke E3
R4. Association dengan aggregation=composite dari E4 ke E5 "sresultsFile_variableMapping_1"
R5. Generalization dari E6 ke E5
R6. Association dengan aggregation=composite dari E4 ke E7 "resultsFile_fileFormat_1"
R7. Generalization dari E8 ke E7
R8. Association dengan aggregation=composite dari E6 ke E14 "byColumnIndex_columnIndexToVariable_1"
R9. Association dari E17 ke E9 "toConstant_columnConstants_1"
R10. Association dari E16 ke E15 "toVariable_variable_1"
R11. Generalization dari E16 ke E14
R12. Generalization dari E17 ke E14
R13. Association dengan aggregation=composite dari E22 ke E19 "log_logLine_1"
R14. Association dengan aggregation=composite dari E1 ke E18 "execution_analysisResult_1"
R15. Association dengan aggregation=composite dari E4 ke E21
R16. Generalization dari E23 ke E2
R17. Generalization dari E22 ke E2
R18. Association dengan aggregation=composite dari E1 ke E20 "execution_experimentalSetting_1"
R19. Generalization dari E24 ke E7
