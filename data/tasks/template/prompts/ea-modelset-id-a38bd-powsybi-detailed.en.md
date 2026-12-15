Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 10 relationships.
Title: PowSyBI Detailed

Elements:
E1. ApplicationFunction "Importer"
E2. ApplicationFunction "Exporter"
E3. ApplicationFunction "Optimal Power flow"
E4. ApplicationFunction "Power Flow Analysis"
E5. ApplicationFunction "Contingency Analysis"
E6. ApplicationFunction "Sensitivity analysis"
E7. ApplicationFunction "Security Assessment"
E8. ApplicationComponent "PowSyBI"
E9. ApplicationComponent "PowSyBl CIM-based SLD generator" (inside E8)
E10. ApplicationComponent "PowSyBl Importers" (inside E8)
E11. ApplicationComponent "PowSyBl exporters" (inside E8)
E12. ApplicationComponent "Metrix" (inside E8)
E13. ApplicationComponent "Open Load Flow" (inside E8)
E14. ApplicationFunction "CIM-based SLD generator"
E15. ApplicationComponent "PowSyBl area diagram Layout" (inside E8)
E16. ApplicationFunction "Area diagram Layout"
E17. ApplicationComponent "Application File System" (inside E8)
E18. ApplicationComponent "Time series manager" (inside E8)
E19. ApplicationComponent "Slurm job scheduler immplementation" (inside E8)
E20. ApplicationComponent "PowSyBl Automatic SLD generator" (inside E8)
E21. ApplicationFunction "Automatic SLD generator"
E22. ApplicationComponent "MPI parallel implementation" (inside E8)

Relationships:
R1. Realization from E10 to E1
R2. Realization from E11 to E2
R3. Realization from E12 to E3
R4. Realization from E13 to E7
R5. Realization from E13 to E6
R6. Realization from E13 to E4
R7. Realization from E13 to E5
R8. Realization from E9 to E14
R9. Realization from E15 to E16
R10. Realization from E20 to E21
