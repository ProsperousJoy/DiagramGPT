Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 15 hubungan.
Judul: 02_update_symbols_list

Elemen:
E1. ApplicationComponent "update_symbols_list.py"
E2. ApplicationComponent "getApiKey.py"
E3. ApplicationFunction "getApiKey" (di dalam E1)
E4. Artifact "fin_suite4.log"
E5. ApplicationComponent "writeLog.py"
E6. ApplicationFunction "writeLog" (di dalam E1)
E7. ApplicationComponent "financial_modeling_prep.py"
E8. ApplicationFunction "get_symbols_list" (di dalam E1)
E9. ApplicationComponent "investment_db.py"
E10. ApplicationFunction "put_symbols_list_checked" (di dalam E1)
E11. ApplicationFunction "put_symbols_list" (di dalam E1)
E12. Artifact "fmg.symbolslist"
E13. ApplicationFunction "put_symbols_list_updated" (di dalam E1)

Hubungan:
R1. Access dengan accessType=Write dari E1 ke E4
R2. Access dengan accessType=Write dari E1 ke E12
R3. Access dengan accessType=Write dari E10 ke E12
R4. Access dengan accessType=Write dari E11 ke E12
R5. Access dengan accessType=Write dari E13 ke E12
R6. Assignment dari E9 ke E11
R7. Assignment dari E9 ke E10
R8. Assignment dari E9 ke E13
R9. Serving dari E9 ke E1
R10. Assignment dari E5 ke E6
R11. Serving dari E5 ke E1
R12. Assignment dari E2 ke E3
R13. Serving dari E2 ke E1
R14. Assignment dari E7 ke E8
R15. Serving dari E7 ke E1
