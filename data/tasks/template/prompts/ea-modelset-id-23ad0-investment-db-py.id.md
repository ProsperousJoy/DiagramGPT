Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 31 elemen dan 24 hubungan.
Judul: investment_db.py

Elemen:
E1. ApplicationComponent "datetime"
E2. ApplicationComponent "investment_db.py"
E3. ApplicationFunction "get_mysql_data" (di dalam E2)
E4. ApplicationFunction "put_dict_list_to_table" (di dalam E2)
E5. ApplicationComponent "pandas"
E6. ApplicationComponent "sqlalchemy"
E7. ApplicationFunction "put_company_key_stats" (di dalam E2)
E8. ApplicationFunction "put_dict_to_mysql" (di dalam E2)
E9. ApplicationFunction "get_symbols_list_overview" (di dalam E2)
E10. ApplicationFunction "put_company_key_stats_checked" (di dalam E2)
E11. ApplicationFunction "put_symbols_list" (di dalam E2)
E12. ApplicationFunction "put_company_key_stats_updated" (di dalam E2)
E13. Artifact "fmg.companykeystats"
E14. Artifact "fmg.symbolslist"
E15. ApplicationFunction "put_symbols_list_checked" (di dalam E2)
E16. ApplicationFunction "get_company_key_stats_currencies" (di dalam E2)
E17. ApplicationFunction "put_symbols_list_updated" (di dalam E2)
E18. ApplicationFunction "get_company_key_stats_overview" (di dalam E2)
E19. ApplicationFunction "put_symbol_updated" (di dalam E2)
E20. Artifact "fmg.referencedata"
E21. ApplicationFunction "get_quote_to_insert" (di dalam E2)
E22. ApplicationFunction "put_symbol_checked" (di dalam E2)
E23. ApplicationFunction "put_quote" (di dalam E2)
E24. ApplicationFunction "set_quote_to_stream_only" (di dalam E2)
E25. ApplicationFunction "get_quote_list" (di dalam E2)
E26. Artifact "fmg.quote"
E27. ApplicationFunction "get_last_quote" (di dalam E2)
E28. ApplicationFunction "put_fx" (di dalam E2)
E29. Artifact "fmg.fx_eur"
E30. ApplicationFunction "get_fx_list" (di dalam E2)
E31. ApplicationFunction "get_last_fx" (di dalam E2)

Hubungan:
R1. Serving dari E1 ke E2
R2. Serving dari E5 ke E2
R3. Serving dari E6 ke E2
R4. Access dengan accessType=Write dari E7 ke E13
R5. Serving dari E7 ke E8
R6. Access dengan accessType=Write dari E10 ke E13
R7. Access dengan accessType=Write dari E12 ke E13
R8. Access dengan accessType=Read dari E16 ke E13
R9. Access dengan accessType=Read dari E18 ke E13
R10. Access dengan accessType=Read dari E27 ke E26
R11. Access dengan accessType=Read dari E25 ke E26
R12. Access dengan accessType=Write dari E23 ke E26
R13. Access dengan accessType=Write dari E28 ke E29
R14. Access dengan accessType=Read dari E30 ke E29
R15. Access dengan accessType=Read dari E31 ke E29
R16. Serving dari E8 ke E4
R17. Serving dari E8 ke E23
R18. Serving dari E8 ke E28
R19. Access dengan accessType=Read dari E9 ke E14
R20. Access dengan accessType=Write dari E11 ke E14
R21. Access dengan accessType=Write dari E15 ke E14
R22. Access dengan accessType=Write dari E17 ke E14
R23. Access dengan accessType=Read dari E21 ke E20
R24. Access dengan accessType=Write dari E24 ke E20
