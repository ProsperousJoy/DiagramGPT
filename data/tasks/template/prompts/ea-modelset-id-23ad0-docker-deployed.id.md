Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 55 elemen dan 54 hubungan.
Judul: docker_deployed

Elemen:
E1. Artifact "fmg.function_log"
E2. Node "fmg_basic_symbolslist"
E3. Node "fmg_fun_balancesheet"
E4. ApplicationComponent "update_symbols_list.py" (di dalam E2)
E5. Artifact "fmg.symbolslist"
E6. ApplicationComponent "update_balance_sheet_statement.py" (di dalam E3)
E7. Artifact "fmg.balancesheetstatement"
E8. Artifact "fmg.edcbps_eur_overview"
E9. Label "29.07.2022 YELLOW = Scheduled function"
E10. TechnologyFunction "fmg.update_companykeystats_with_new_symbolslist_items"
E11. Node "fmg_fun_cashflow"
E12. Node "fmg_basic_companykeystats"
E13. ApplicationComponent "update_cash_flow_statement.py" (di dalam E11)
E14. Artifact "fmg.cashflowstatement"
E15. TechnologyFunction "fmg.recreate_edbcs_eur_overview_from_edcbps_eur"
E16. ApplicationComponent "update_company_key_stats.py" (di dalam E12)
E17. Artifact "fmg.companykeystats"
E18. Node "fmg_analyze_board"
E19. Node "fmg_fun_income"
E20. Artifact "fmg.validation_board"
E21. ApplicationComponent "analyze_board.py" (di dalam E18)
E22. Artifact "fmg.incomestatement"
E23. TechnologyFunction "fmg.update_edcbps_eur_with_fx_eur"
E24. Artifact "fmg.edcbps_eur"
E25. ApplicationComponent "update_income_statement.py" (di dalam E19)
E26. TechnologyFunction "fmg.update_referencedata_with_companykeystats"
E27. Node "fmg_analyze_optimization"
E28. Node "fmg_load_fx"
E29. TechnologyFunction "fmg.find_dataset"
E30. ApplicationComponent "analyze_optimization.py" (di dalam E27)
E31. Artifact "fmg.validation_optimization"
E32. ApplicationComponent "update_fx.py" (di dalam E28)
E33. Artifact "fmg.fx_eur"
E34. TechnologyFunction "fmg.update_overview_eur_with_companykeystats_and_fx_eur"
E35. Node "fmg_stream_fx"
E36. Node "fmg_analyze_correlation"
E37. ApplicationComponent "insert_referencedata.py"
E38. ApplicationComponent "update_fx_stream.py" (di dalam E35)
E39. Artifact "fmg.overview_eur"
E40. ApplicationComponent "analyze_correlation.py" (di dalam E36)
E41. Artifact "fmg.validation_correlation"
E42. Node "fmg_load_quote"
E43. Node "fmg_analyze_pvs"
E44. Artifact "fmg.referencedata"
E45. ApplicationComponent "update_quote.py" (di dalam E42)
E46. Artifact "fmg.quote"
E47. TechnologyEvent "AFTER INSERT/UPDATE"
E48. Artifact "fmg.quote_eur"
E49. ApplicationComponent "analyze_pvs.py" (di dalam E43)
E50. Artifact "fmg.validation_pvs"
E51. Node "fmg_stream_quote"
E52. ApplicationComponent "update_quote_stream.py" (di dalam E51)
E53. TechnologyFunction "fmg.analyze_fx"
E54. Artifact "fmg.portfolio"
E55. TechnologyFunction "fmg.get_edcbps_history"

Hubungan:
R1. Access dengan accessType=Write dari E40 ke E41
R2. Access dengan accessType=Read dari E40 ke E48
R3. Access dengan accessType=Write dari E30 ke E31
R4. Access dengan accessType=Read dari E49 ke E48
R5. Access dengan accessType=Write dari E49 ke E50
R6. Access dengan accessType=Write dari E21 ke E20
R7. Access dengan accessType=ReadWrite dari E52 ke E46
R8. Access dengan accessType=ReadWrite dari E38 ke E33
R9. Access dengan accessType=Write dari E45 ke E46
R10. Access dengan accessType=Read dari E45 ke E44
R11. Access dengan accessType=Read dari E32 ke E17
R12. Access dengan accessType=Write dari E32 ke E33
R13. Access dengan accessType=Write dari E6 ke E7
R14. Access dengan accessType=Read dari E6 ke E17
R15. Access dengan accessType=Write dari E13 ke E14
R16. Access dengan accessType=Read dari E13 ke E17
R17. Access dengan accessType=Write dari E25 ke E22
R18. Access dengan accessType=Read dari E25 ke E17
R19. Access dengan accessType=ReadWrite dari E16 ke E17
R20. Access dengan accessType=Write dari E4 ke E5
R21. Access dengan accessType=Read dari E10 ke E5
R22. Access dengan accessType=Write dari E10 ke E17
R23. Access dengan accessType=Write dari E10 ke E1
R24. Access dengan accessType=Write dari E37 ke E44
R25. Access dengan accessType=Read dari E37 ke E17
R26. Triggering dari E37 ke E29
R27. Flow dari E29 ke E37
R28. Access dengan accessType=Read dari E29 ke E39
R29. Access dengan accessType=Read dari E29 ke E8
R30. Access dengan accessType=Write dari E29 ke E1
R31. Access dengan accessType=Read dari E47 ke E46
R32. Access dengan accessType=Read dari E47 ke E33
R33. Access dengan accessType=Write dari E47 ke E48
R34. Access dengan accessType=Read dari E34 ke E17
R35. Access dengan accessType=Read dari E34 ke E33
R36. Access dengan accessType=Write dari E34 ke E39
R37. Access dengan accessType=Write dari E34 ke E1
R38. Access dengan accessType=Read dari E15 ke E24
R39. Access dengan accessType=Write dari E15 ke E8
R40. Access dengan accessType=Write dari E15 ke E1
R41. Access dengan accessType=Read dari E53 ke E33
R42. Access dengan accessType=Write dari E53 ke E1
R43. Access dengan accessType=Read dari E55 ke E48
R44. Access dengan accessType=Read dari E55 ke E44
R45. Access dengan accessType=Read dari E55 ke E24
R46. Access dengan accessType=Write dari E55 ke E1
R47. Access dengan accessType=Write dari E23 ke E24
R48. Access dengan accessType=Read dari E23 ke E7
R49. Access dengan accessType=Read dari E23 ke E22
R50. Access dengan accessType=Read dari E23 ke E14
R51. Access dengan accessType=Write dari E23 ke E1
R52. Access dengan accessType=Read dari E26 ke E17
R53. Access dengan accessType=Write dari E26 ke E44
R54. Access dengan accessType=Write dari E26 ke E1
