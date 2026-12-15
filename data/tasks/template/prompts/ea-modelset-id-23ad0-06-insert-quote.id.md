Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 10 hubungan.
Judul: 06_insert_quote

Elemen:
E1. ApplicationComponent "update_quote.py"
E2. ApplicationComponent "getApiKey.py"
E3. ApplicationFunction "getApiKey" (di dalam E1)
E4. Artifact "fin_suite4.log"
E5. ApplicationComponent "writeLog.py"
E6. ApplicationFunction "writeLog" (di dalam E1)
E7. ApplicationComponent "investment_db.py"
E8. ApplicationFunction "get_quote_to_insert" (di dalam E1)
E9. Artifact "fmg.referencedata"
E10. ApplicationComponent "financial_modeling_prep.py"
E11. ApplicationFunction "get_quote_serie" (di dalam E1)
E12. Artifact "fmg.quote"
E13. ApplicationFunction "put_dict_list_to_table" (di dalam E1)
E14. ApplicationFunction "set_quote_to_stream_only" (di dalam E1)

Hubungan:
R1. Access dengan accessType=Write dari E1 ke E4
R2. Access dengan accessType=Write dari E1 ke E12
R3. Access dengan accessType=Read dari E8 ke E9
R4. Access dengan accessType=Write dari E14 ke E9
R5. Assignment dari E7 ke E13
R6. Assignment dari E7 ke E14
R7. Assignment dari E7 ke E8
R8. Assignment dari E10 ke E11
R9. Assignment dari E2 ke E3
R10. Assignment dari E5 ke E6
