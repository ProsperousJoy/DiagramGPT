Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 13 hubungan.
Judul: EA-ADO Landscape, Interaction

Elemen:
E1. Label "ESDC Enterprise Architecture Workload Management Landscape"
E2. Label "v0.1.2022-05-02"
E3. Node "ESDC Azure Tenant"
E4. Node "ESDC EDC"
E5. SystemSoftware "AER Workload Management <<ADO>>" (di dalam E3)
E6. SystemSoftware "SAS Workload Management <<ADO>>" (di dalam E3)
E7. SystemSoftware "EAS Workload Management <<Azure DevOps On Prem>>" (di dalam E4)
E8. SystemSoftware "TA Workload Management <<ADO>>" (di dalam E3)
E9. SystemSoftware "BAAO Workload Management <<ADO>>" (di dalam E3)
E10. SystemSoftware "BDM EA Workload Management <<ADO>>" (di dalam E3)
E11. SystemSoftware "CDO Workload Management <<ADO>>" (di dalam E3)
E12. SystemSoftware "BDM EA Workload Management <<MS Planner>>" (di dalam E3)

Hubungan:
R1. Flow dari E5 ke E6 "AER Feature No"
R2. Flow dari E6 ke E5 "SAS Feature No"
R3. Flow dari E6 ke E11
R4. Flow dari E6 ke E8
R5. Flow dari E6 ke E9
R6. Flow dari E6 ke E10
R7. Flow dari E6 ke E7
R8. Flow dari E9 ke E6
R9. Flow dari E8 ke E6
R10. Flow dari E10 ke E6
R11. Flow dari E11 ke E6
R12. Flow dari E12 ke E10 "Planned Migration"
R13. Flow dari E7 ke E6
