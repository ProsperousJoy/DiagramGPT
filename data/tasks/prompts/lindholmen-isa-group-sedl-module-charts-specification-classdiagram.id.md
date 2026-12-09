Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 13 elemen dan 17 hubungan.
Judul: Specification ClassDiagram

Elemen:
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

Hubungan:
R1. Generalization dari E1 ke ?
R2. Generalization dari E3 ke E1
R3. Generalization dari E2 ke E1
R4. Generalization dari E4 ke E1
R5. Generalization dari E5 ke E1
R6. Generalization dari E6 ke E13
R7. Association dengan aggregation=composite dari E6 ke E2
R8. Generalization dari E7 ke E13
R9. Generalization dari E8 ke E13
R10. Association dengan aggregation=composite dari E8 ke E4
R11. Association dengan aggregation=composite dari E7 ke E3
R12. Association dengan aggregation=composite dari E9 ke E10
R13. Association dengan aggregation=composite dari E8 ke E9
R14. Association dengan aggregation=composite dari E7 ke E11
R15. Generalization dari E12 ke E13
R16. Association dengan aggregation=composite dari E12 ke E5
R17. Generalization dari E13 ke ?
