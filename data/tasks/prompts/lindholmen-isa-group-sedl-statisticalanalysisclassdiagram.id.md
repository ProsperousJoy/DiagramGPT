Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 34 elemen dan 43 hubungan.
Judul: StatisticalAnalysisClassDiagram

Elemen:
E1. Class "Statistic"
E2. Class "StatisticalAnalysisSpec"
E3. Class "AnalysisSpecificationGroup"
E4. Class "Ranking"
E5. Class "RankingResult"
E6. Class "CentralTendencyMeasure"
E7. Class "DescriptiveStatistic"
E8. Class "InferentialStatistic"
E9. Class "VariabilityMeasure"
E10. Class "StandardDeviation"
E11. Class "InterquartileRange"
E12. Class "Range"
E13. Class "Mean"
E14. Class "Median"
E15. Class "Mode"
E16. Class "ConfidenceInterval"
E17. Class "CorrelationCoeficient"
E18. Class "TestOfHypothesis"
E19. Class "AssociationalAnalysis"
E20. Class "NHST"
E21. Class "StatisticalTestAssertion"
E22. Class "PValue"
E23. Class "AnalysisResult"
E24. Class "StatisticalAnalysisResult"
E25. Class "DescriptiveStatisticValue"
E26. Class "ConfidenceIntervalValue"
E27. Class "CorrelationValue"
E28. Class "Assertion"
E29. Class "Rank"
E30. Class "Level"
E31. Class "Factor"
E32. Class "DatasetSpecification"
E33. Class "EffectSizeEstimator"
E34. Class "EffectSizeEstimate"

Hubungan:
R1. Association dengan aggregation=composite dari E2 ke E1 "statisticalAnalysisSpecification_statistic_1"
R2. Generalization dari E2 ke E3
R3. Generalization dari E4 ke E1
R4. Generalization dari E7 ke E1
R5. Generalization dari E8 ke E1
R6. Generalization dari E6 ke E7
R7. Generalization dari E9 ke E7
R8. Generalization dari E11 ke E9
R9. Generalization dari E10 ke E9
R10. Generalization dari E12 ke E9
R11. Generalization dari E14 ke E6
R12. Generalization dari E15 ke E6
R13. Generalization dari E13 ke E6
R14. Association dari E4 ke E5 "ranking_rankingResult_1"
R15. Generalization dari E16 ke E8
R16. Association dengan aggregation=composite dari E4 ke E7
R17. Generalization dari E17 ke E19
R18. Generalization dari E18 ke E8
R19. Generalization dari E20 ke E18
R20. Generalization dari E19 ke E8
R21. Generalization dari E24 ke E23
R22. Generalization dari E22 ke E24
R23. Generalization dari E5 ke E24
R24. Generalization dari E25 ke E24
R25. Association dari E25 ke E7 "descriptiveStatisticValue_descriptiveStatistic_1"
R26. Association dari E22 ke E20 "pValue_nHST_1"
R27. Generalization dari E27 ke E24
R28. Generalization dari E26 ke E24
R29. Association dari E26 ke E16 "confiicenceIntervalValue_confidenceInnterval_1"
R30. Association dari E27 ke E17 "correlationValue_correlationCoeficient_1"
R31. Generalization dari E21 ke E28
R32. Association dengan aggregation=composite dari E8 ke E21 "inferentialStatistic_statisticalTestAssertion_1"
R33. Association dengan aggregation=composite dari E5 ke E29 "rankingResult_rank_1"
R34. Association dari E29 ke E30 "rank_level_1"
R35. Association dari E4 ke E31 "ranking_independentVariable_1"
R36. Association dari E25 ke E30 "descriptiveStatisticValue_level_1"
R37. Association dengan aggregation=composite dari E1 ke E32
R38. Association dengan aggregation=composite dari E23 ke E32
R39. Association dengan aggregation=composite dari E20 ke E20
R40. Association dengan aggregation=composite dari E22 ke E22
R41. Generalization dari E33 ke E8
R42. Generalization dari E34 ke E24
R43. Association dari E33 ke E34
