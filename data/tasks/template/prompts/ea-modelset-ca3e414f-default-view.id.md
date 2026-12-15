Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 5 hubungan.
Judul: Default View

Elemen:
E1. Grouping "Package"
E2. Grouping "OS"
E3. Grouping "Controller" (di dalam E1)
E4. Grouping "Model" (di dalam E3)
E5. ApplicationComponent "Linux Kernel" (di dalam E2)
E6. DataObject "Main" (di dalam E3)
E7. DataObject "GI" (di dalam E4)
E8. DataObject "Helpers" (di dalam E4)
E9. ApplicationComponent "Python" (di dalam E2)
E10. DataObject "SAT" (di dalam E4)
E11. ApplicationComponent "Traces" (di dalam E2)
E12. Grouping "Assets (Storage)" (di dalam E3)
E13. ApplicationService "Graphs" (di dalam E12)
E14. ApplicationService "Systems" (di dalam E12)
E15. ApplicationService "Cryptominisat" (di dalam E12)
E16. ApplicationService "Results" (di dalam E12)

Hubungan:
R1. Triggering dari E2 ke E12
R2. Triggering dari E4 ke E2
R3. Association dari E7 ke E10
R4. Association dari E7 ke E8
R5. Association dari E10 ke E8
