Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 18 hubungan.
Judul: 05_update_annual_report_data

Elemen:
E1. ApplicationComponent "update_income_statement.py"
E2. ApplicationComponent "update_balance_sheet_statement.py"
E3. ApplicationComponent "update_cash_flow_statement.py"
E4. ApplicationComponent "getApiKey.py"
E5. ApplicationFunction "getApiKey" (di dalam E1)
E6. ApplicationComponent "writeLog.py"
E7. ApplicationFunction "writeLog" (di dalam E1)
E8. Artifact "fin_suite4.log"
E9. ApplicationFunction "get_company_key_stats_overview" (di dalam E1)
E10. Artifact "fmg.companykeystats"
E11. ApplicationComponent "financial_modeling_prep.py"
E12. ApplicationFunction "get_income_statement" (di dalam E1)
E13. ApplicationComponent "investment_db.py"
E14. ApplicationFunction "put_symbol_checked" (di dalam E1)
E15. Artifact "fmg.incomestatement"
E16. Artifact "fmg.balancesheetstatement"
E17. Artifact "fmg.cashflowstatement"
E18. ApplicationFunction "put_dict_list_to_table" (di dalam E1)
E19. ApplicationFunction "put_symbol_updated" (di dalam E1)

Hubungan:
R1. Assignment dari E4 ke E5
R2. Serving dari E4 ke E1
R3. Assignment dari E6 ke E7
R4. Serving dari E6 ke E1
R5. Assignment dari E11 ke E12
R6. Serving dari E11 ke E1
R7. Assignment dari E13 ke E9
R8. Assignment dari E13 ke E14
R9. Assignment dari E13 ke E18
R10. Assignment dari E13 ke E19
R11. Serving dari E13 ke E1
R12. Access dengan accessType=Write dari E1 ke E8
R13. Access dengan accessType=Write dari E1 ke E15
R14. Access dengan accessType=Read dari E9 ke E10
R15. Access dengan accessType=Write dari E2 ke E8
R16. Access dengan accessType=Write dari E2 ke E16
R17. Access dengan accessType=Write dari E3 ke E8
R18. Access dengan accessType=Write dari E3 ke E17
