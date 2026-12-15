Draw the following UML diagram in UML XMI. It has 34 elements and 43 relationships.
Title: StatisticalAnalysisClassDiagram

Elements:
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

Relationships:
R1. Association with aggregation=composite from E2 to E1 "statisticalAnalysisSpecification_statistic_1"
R2. Generalization from E2 to E3
R3. Generalization from E4 to E1
R4. Generalization from E7 to E1
R5. Generalization from E8 to E1
R6. Generalization from E6 to E7
R7. Generalization from E9 to E7
R8. Generalization from E11 to E9
R9. Generalization from E10 to E9
R10. Generalization from E12 to E9
R11. Generalization from E14 to E6
R12. Generalization from E15 to E6
R13. Generalization from E13 to E6
R14. Association from E4 to E5 "ranking_rankingResult_1"
R15. Generalization from E16 to E8
R16. Association with aggregation=composite from E4 to E7
R17. Generalization from E17 to E19
R18. Generalization from E18 to E8
R19. Generalization from E20 to E18
R20. Generalization from E19 to E8
R21. Generalization from E24 to E23
R22. Generalization from E22 to E24
R23. Generalization from E5 to E24
R24. Generalization from E25 to E24
R25. Association from E25 to E7 "descriptiveStatisticValue_descriptiveStatistic_1"
R26. Association from E22 to E20 "pValue_nHST_1"
R27. Generalization from E27 to E24
R28. Generalization from E26 to E24
R29. Association from E26 to E16 "confiicenceIntervalValue_confidenceInnterval_1"
R30. Association from E27 to E17 "correlationValue_correlationCoeficient_1"
R31. Generalization from E21 to E28
R32. Association with aggregation=composite from E8 to E21 "inferentialStatistic_statisticalTestAssertion_1"
R33. Association with aggregation=composite from E5 to E29 "rankingResult_rank_1"
R34. Association from E29 to E30 "rank_level_1"
R35. Association from E4 to E31 "ranking_independentVariable_1"
R36. Association from E25 to E30 "descriptiveStatisticValue_level_1"
R37. Association with aggregation=composite from E1 to E32
R38. Association with aggregation=composite from E23 to E32
R39. Association with aggregation=composite from E20 to E20
R40. Association with aggregation=composite from E22 to E22
R41. Generalization from E33 to E8
R42. Generalization from E34 to E24
R43. Association from E33 to E34
