Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 10 hubungan.
Judul: Application Behavior (Target)

Elemen:
E1. BusinessFunction "Actuarial"
E2. BusinessObject "Aggregate Customer Information"
E3. BusinessFunction "Underwriting"
E4. BusinessProcess "Calculate Insurance Premium"
E5. DataObject "Customer Profile Data"
E6. ApplicationComponent "Data Warehousing Solution"
E7. ApplicationProcess "Process Data" (di dalam E6)
E8. ApplicationProcess "Aggregate Data" (di dalam E7)
E9. ApplicationProcess "Analyze Data" (di dalam E7)
E10. ApplicationProcess "Report Data" (di dalam E7)
E11. Artifact "Real-Time Customer Data"
E12. TechnologyFunction "Data Acquisition"

Hubungan:
R1. Flow dari E12 ke E8
R2. Association dari R1 ke E11
R3. Serving dari E6 ke E1
R4. Flow dari E10 ke E4
R5. Association dari R4 ke E5
R6. Triggering dari E9 ke E10
R7. Triggering dari E8 ke E9
R8. Flow dari E4 ke E3
R9. Flow dari E4 ke E1
R10. Association dari R9 ke E2
