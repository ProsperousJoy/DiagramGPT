Draw the following UML diagram in UML XMI. It has 13 elements and 17 relationships.
Title: Specification ClassDiagram

Elements:
E1. Class "StatisticalChart"
E2. Class "Histogram"
E3. Class "ScatterPlot"
E4. Class "BoxPlot"
E5. Class "PieChart"
E6. Class "HistogramResult"
E7. Class "ScatterPlotResult"
E8. Class "BoxPlotResult"
E9. Class "SerieBox"
E10. Class "Outlier"
E11. Class "Serie"
E12. Class "PieChartResult"
E13. Class "StatisticalChartResult"

Relationships:
R1. Generalization from E1 to ?
R2. Generalization from E3 to E1
R3. Generalization from E2 to E1
R4. Generalization from E4 to E1
R5. Generalization from E5 to E1
R6. Generalization from E6 to E13
R7. Association with aggregation=composite from E6 to E2
R8. Generalization from E7 to E13
R9. Generalization from E8 to E13
R10. Association with aggregation=composite from E8 to E4
R11. Association with aggregation=composite from E7 to E3
R12. Association with aggregation=composite from E9 to E10
R13. Association with aggregation=composite from E8 to E9
R14. Association with aggregation=composite from E7 to E11
R15. Generalization from E12 to E13
R16. Association with aggregation=composite from E12 to E5
R17. Generalization from E13 to ?
