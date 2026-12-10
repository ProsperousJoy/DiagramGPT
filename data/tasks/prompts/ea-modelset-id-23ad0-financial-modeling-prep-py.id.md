Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 12 hubungan.
Judul: financial_modeling_prep.py

Elemen:
E1. ApplicationComponent "json"
E2. ApplicationComponent "financial_modeling_prep.py"
E3. ApplicationFunction "get_symbols_list" (di dalam E2)
E4. ApplicationFunction "get_jsonparsed_data" (di dalam E2)
E5. ApplicationFunction "get_company_key_stats" (di dalam E2)
E6. ApplicationComponent "certifi"
E7. ApplicationComponent "urllib"
E8. ApplicationFunction "get_fx_eur" (di dalam E2)
E9. ApplicationFunction "get_financial_statement" (di dalam E2)
E10. ApplicationFunction "get_quote" (di dalam E2)
E11. ApplicationFunction "get_balance_sheet_statement" (di dalam E2)
E12. ApplicationFunction "get_quote_serie" (di dalam E2)
E13. ApplicationFunction "get_cash_flow_statement" (di dalam E2)
E14. ApplicationFunction "get_income_statement" (di dalam E2)

Hubungan:
R1. Serving dari E4 ke E8
R2. Serving dari E4 ke E12
R3. Serving dari E4 ke E9
R4. Serving dari E4 ke E3
R5. Serving dari E4 ke E5
R6. Serving dari E4 ke E14
R7. Serving dari E4 ke E11
R8. Serving dari E4 ke E13
R9. Serving dari E4 ke E10
R10. Serving dari E1 ke E2
R11. Serving dari E6 ke E2
R12. Serving dari E7 ke E2
