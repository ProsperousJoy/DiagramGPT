Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 25 elemen dan 19 hubungan.
Judul: Execution

Elemen:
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
E12. EnumerationLiteral "ExperimentalSubjectId" (di dalam E11)
E13. EnumerationLiteral "Ignore" (di dalam E11)
E14. EnumerationLiteral "ExperimentalGroupId" (di dalam E11)
E15. EnumerationLiteral "Timestamp" (di dalam E11)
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

Hubungan:
R1. Association dengan aggregation=composite dari E1 ke E2 "execution_log_1"
R2. Association dengan aggregation=composite dari E1 ke E3 "execution_experimentalResult_1"
R3. Generalization dari E4 ke E3
R4. Association dengan aggregation=composite dari E4 ke E5 "sresultsFile_variableMapping_1"
R5. Generalization dari E6 ke E5
R6. Association dengan aggregation=composite dari E4 ke E7 "resultsFile_fileFormat_1"
R7. Generalization dari E8 ke E7
R8. Generalization dari E9 ke E7
R9. Generalization dari E10 ke E7
R10. Association dari E19 ke E11 "toConstant_columnConstants_1"
R11. Association dari E18 ke E17 "toVariable_variable_1"
R12. Generalization dari E18 ke E16
R13. Generalization dari E19 ke E16
R14. Association dengan aggregation=composite dari E24 ke E21 "log_logLine_1"
R15. Association dengan aggregation=composite dari E1 ke E20 "execution_analysisResult_1"
R16. Association dengan aggregation=composite dari E1 ke E22 "execution_experimentalSetting_1"
R17. Association dengan aggregation=composite dari E4 ke E23
R18. Generalization dari E25 ke E2
R19. Generalization dari E24 ke E2
