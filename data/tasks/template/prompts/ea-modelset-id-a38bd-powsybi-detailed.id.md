Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 10 hubungan.
Judul: PowSyBI Detailed

Elemen:
E1. ApplicationFunction "Importer"
E2. ApplicationFunction "Exporter"
E3. ApplicationFunction "Optimal Power flow"
E4. ApplicationFunction "Power Flow Analysis"
E5. ApplicationFunction "Contingency Analysis"
E6. ApplicationFunction "Sensitivity analysis"
E7. ApplicationFunction "Security Assessment"
E8. ApplicationComponent "PowSyBI"
E9. ApplicationComponent "PowSyBl CIM-based SLD generator" (di dalam E8)
E10. ApplicationComponent "PowSyBl Importers" (di dalam E8)
E11. ApplicationComponent "PowSyBl exporters" (di dalam E8)
E12. ApplicationComponent "Metrix" (di dalam E8)
E13. ApplicationComponent "Open Load Flow" (di dalam E8)
E14. ApplicationFunction "CIM-based SLD generator"
E15. ApplicationComponent "PowSyBl area diagram Layout" (di dalam E8)
E16. ApplicationFunction "Area diagram Layout"
E17. ApplicationComponent "Application File System" (di dalam E8)
E18. ApplicationComponent "Time series manager" (di dalam E8)
E19. ApplicationComponent "Slurm job scheduler immplementation" (di dalam E8)
E20. ApplicationComponent "PowSyBl Automatic SLD generator" (di dalam E8)
E21. ApplicationFunction "Automatic SLD generator"
E22. ApplicationComponent "MPI parallel implementation" (di dalam E8)

Hubungan:
R1. Realization dari E10 ke E1
R2. Realization dari E11 ke E2
R3. Realization dari E12 ke E3
R4. Realization dari E13 ke E7
R5. Realization dari E13 ke E6
R6. Realization dari E13 ke E4
R7. Realization dari E13 ke E5
R8. Realization dari E9 ke E14
R9. Realization dari E15 ke E16
R10. Realization dari E20 ke E21
