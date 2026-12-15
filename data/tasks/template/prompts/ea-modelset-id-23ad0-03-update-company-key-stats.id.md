Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 17 hubungan.
Judul: 03_update_company_key_stats

Elemen:
E1. ApplicationComponent "update_company_key_stats.py"
E2. ApplicationComponent "getApiKey.py"
E3. ApplicationFunction "getApiKey" (di dalam E1)
E4. Artifact "fin_suite4.log"
E5. ApplicationComponent "writeLog.py"
E6. ApplicationFunction "writeLog" (di dalam E1)
E7. ApplicationFunction "get_company_key_stats_overview" (di dalam E1)
E8. ApplicationComponent "investment_db.py"
E9. ApplicationFunction "get_company_key_stats" (di dalam E1)
E10. ApplicationComponent "financial_modeling_prep.py"
E11. ApplicationFunction "put_company_key_stats_checked" (di dalam E1)
E12. Artifact "fmg.companykeystats"
E13. ApplicationFunction "put_company_key_stats" (di dalam E1)
E14. ApplicationFunction "put_company_key_stats_updated" (di dalam E1)

Hubungan:
R1. Access dengan accessType=Write dari E1 ke E4
R2. Access dengan accessType=ReadWrite dari E1 ke E12
R3. Access dengan accessType=Read dari E7 ke E12
R4. Access dengan accessType=Write dari E11 ke E12
R5. Access dengan accessType=Write dari E13 ke E12
R6. Access dengan accessType=Write dari E14 ke E12
R7. Assignment dari E10 ke E9
R8. Serving dari E10 ke E1
R9. Assignment dari E8 ke E7
R10. Assignment dari E8 ke E11
R11. Assignment dari E8 ke E13
R12. Assignment dari E8 ke E14
R13. Serving dari E8 ke E1
R14. Assignment dari E5 ke E6
R15. Serving dari E5 ke E1
R16. Assignment dari E2 ke E3
R17. Serving dari E2 ke E1
