Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 55 elements and 54 relationships.
Title: docker_deployed

Elements:
E1. Artifact "fmg.function_log"
E2. Node "fmg_basic_symbolslist"
E3. Node "fmg_fun_balancesheet"
E4. ApplicationComponent "update_symbols_list.py" (inside E2)
E5. Artifact "fmg.symbolslist"
E6. ApplicationComponent "update_balance_sheet_statement.py" (inside E3)
E7. Artifact "fmg.balancesheetstatement"
E8. Artifact "fmg.edcbps_eur_overview"
E9. Label "29.07.2022 YELLOW = Scheduled function"
E10. TechnologyFunction "fmg.update_companykeystats_with_new_symbolslist_items"
E11. Node "fmg_fun_cashflow"
E12. Node "fmg_basic_companykeystats"
E13. ApplicationComponent "update_cash_flow_statement.py" (inside E11)
E14. Artifact "fmg.cashflowstatement"
E15. TechnologyFunction "fmg.recreate_edbcs_eur_overview_from_edcbps_eur"
E16. ApplicationComponent "update_company_key_stats.py" (inside E12)
E17. Artifact "fmg.companykeystats"
E18. Node "fmg_analyze_board"
E19. Node "fmg_fun_income"
E20. Artifact "fmg.validation_board"
E21. ApplicationComponent "analyze_board.py" (inside E18)
E22. Artifact "fmg.incomestatement"
E23. TechnologyFunction "fmg.update_edcbps_eur_with_fx_eur"
E24. Artifact "fmg.edcbps_eur"
E25. ApplicationComponent "update_income_statement.py" (inside E19)
E26. TechnologyFunction "fmg.update_referencedata_with_companykeystats"
E27. Node "fmg_analyze_optimization"
E28. Node "fmg_load_fx"
E29. TechnologyFunction "fmg.find_dataset"
E30. ApplicationComponent "analyze_optimization.py" (inside E27)
E31. Artifact "fmg.validation_optimization"
E32. ApplicationComponent "update_fx.py" (inside E28)
E33. Artifact "fmg.fx_eur"
E34. TechnologyFunction "fmg.update_overview_eur_with_companykeystats_and_fx_eur"
E35. Node "fmg_stream_fx"
E36. Node "fmg_analyze_correlation"
E37. ApplicationComponent "insert_referencedata.py"
E38. ApplicationComponent "update_fx_stream.py" (inside E35)
E39. Artifact "fmg.overview_eur"
E40. ApplicationComponent "analyze_correlation.py" (inside E36)
E41. Artifact "fmg.validation_correlation"
E42. Node "fmg_load_quote"
E43. Node "fmg_analyze_pvs"
E44. Artifact "fmg.referencedata"
E45. ApplicationComponent "update_quote.py" (inside E42)
E46. Artifact "fmg.quote"
E47. TechnologyEvent "AFTER INSERT/UPDATE"
E48. Artifact "fmg.quote_eur"
E49. ApplicationComponent "analyze_pvs.py" (inside E43)
E50. Artifact "fmg.validation_pvs"
E51. Node "fmg_stream_quote"
E52. ApplicationComponent "update_quote_stream.py" (inside E51)
E53. TechnologyFunction "fmg.analyze_fx"
E54. Artifact "fmg.portfolio"
E55. TechnologyFunction "fmg.get_edcbps_history"

Relationships:
R1. Access with accessType=Write from E40 to E41
R2. Access with accessType=Read from E40 to E48
R3. Access with accessType=Write from E30 to E31
R4. Access with accessType=Read from E49 to E48
R5. Access with accessType=Write from E49 to E50
R6. Access with accessType=Write from E21 to E20
R7. Access with accessType=ReadWrite from E52 to E46
R8. Access with accessType=ReadWrite from E38 to E33
R9. Access with accessType=Write from E45 to E46
R10. Access with accessType=Read from E45 to E44
R11. Access with accessType=Read from E32 to E17
R12. Access with accessType=Write from E32 to E33
R13. Access with accessType=Write from E6 to E7
R14. Access with accessType=Read from E6 to E17
R15. Access with accessType=Write from E13 to E14
R16. Access with accessType=Read from E13 to E17
R17. Access with accessType=Write from E25 to E22
R18. Access with accessType=Read from E25 to E17
R19. Access with accessType=ReadWrite from E16 to E17
R20. Access with accessType=Write from E4 to E5
R21. Access with accessType=Read from E10 to E5
R22. Access with accessType=Write from E10 to E17
R23. Access with accessType=Write from E10 to E1
R24. Access with accessType=Write from E37 to E44
R25. Access with accessType=Read from E37 to E17
R26. Triggering from E37 to E29
R27. Flow from E29 to E37
R28. Access with accessType=Read from E29 to E39
R29. Access with accessType=Read from E29 to E8
R30. Access with accessType=Write from E29 to E1
R31. Access with accessType=Read from E47 to E46
R32. Access with accessType=Read from E47 to E33
R33. Access with accessType=Write from E47 to E48
R34. Access with accessType=Read from E34 to E17
R35. Access with accessType=Read from E34 to E33
R36. Access with accessType=Write from E34 to E39
R37. Access with accessType=Write from E34 to E1
R38. Access with accessType=Read from E15 to E24
R39. Access with accessType=Write from E15 to E8
R40. Access with accessType=Write from E15 to E1
R41. Access with accessType=Read from E53 to E33
R42. Access with accessType=Write from E53 to E1
R43. Access with accessType=Read from E55 to E48
R44. Access with accessType=Read from E55 to E44
R45. Access with accessType=Read from E55 to E24
R46. Access with accessType=Write from E55 to E1
R47. Access with accessType=Write from E23 to E24
R48. Access with accessType=Read from E23 to E7
R49. Access with accessType=Read from E23 to E22
R50. Access with accessType=Read from E23 to E14
R51. Access with accessType=Write from E23 to E1
R52. Access with accessType=Read from E26 to E17
R53. Access with accessType=Write from E26 to E44
R54. Access with accessType=Write from E26 to E1
