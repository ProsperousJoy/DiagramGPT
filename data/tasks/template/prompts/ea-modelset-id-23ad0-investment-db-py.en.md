Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 31 elements and 24 relationships.
Title: investment_db.py

Elements:
E1. ApplicationComponent "datetime"
E2. ApplicationComponent "investment_db.py"
E3. ApplicationFunction "get_mysql_data" (inside E2)
E4. ApplicationFunction "put_dict_list_to_table" (inside E2)
E5. ApplicationComponent "pandas"
E6. ApplicationComponent "sqlalchemy"
E7. ApplicationFunction "put_company_key_stats" (inside E2)
E8. ApplicationFunction "put_dict_to_mysql" (inside E2)
E9. ApplicationFunction "get_symbols_list_overview" (inside E2)
E10. ApplicationFunction "put_company_key_stats_checked" (inside E2)
E11. ApplicationFunction "put_symbols_list" (inside E2)
E12. ApplicationFunction "put_company_key_stats_updated" (inside E2)
E13. Artifact "fmg.companykeystats"
E14. Artifact "fmg.symbolslist"
E15. ApplicationFunction "put_symbols_list_checked" (inside E2)
E16. ApplicationFunction "get_company_key_stats_currencies" (inside E2)
E17. ApplicationFunction "put_symbols_list_updated" (inside E2)
E18. ApplicationFunction "get_company_key_stats_overview" (inside E2)
E19. ApplicationFunction "put_symbol_updated" (inside E2)
E20. Artifact "fmg.referencedata"
E21. ApplicationFunction "get_quote_to_insert" (inside E2)
E22. ApplicationFunction "put_symbol_checked" (inside E2)
E23. ApplicationFunction "put_quote" (inside E2)
E24. ApplicationFunction "set_quote_to_stream_only" (inside E2)
E25. ApplicationFunction "get_quote_list" (inside E2)
E26. Artifact "fmg.quote"
E27. ApplicationFunction "get_last_quote" (inside E2)
E28. ApplicationFunction "put_fx" (inside E2)
E29. Artifact "fmg.fx_eur"
E30. ApplicationFunction "get_fx_list" (inside E2)
E31. ApplicationFunction "get_last_fx" (inside E2)

Relationships:
R1. Serving from E1 to E2
R2. Serving from E5 to E2
R3. Serving from E6 to E2
R4. Access with accessType=Write from E7 to E13
R5. Serving from E7 to E8
R6. Access with accessType=Write from E10 to E13
R7. Access with accessType=Write from E12 to E13
R8. Access with accessType=Read from E16 to E13
R9. Access with accessType=Read from E18 to E13
R10. Access with accessType=Read from E27 to E26
R11. Access with accessType=Read from E25 to E26
R12. Access with accessType=Write from E23 to E26
R13. Access with accessType=Write from E28 to E29
R14. Access with accessType=Read from E30 to E29
R15. Access with accessType=Read from E31 to E29
R16. Serving from E8 to E4
R17. Serving from E8 to E23
R18. Serving from E8 to E28
R19. Access with accessType=Read from E9 to E14
R20. Access with accessType=Write from E11 to E14
R21. Access with accessType=Write from E15 to E14
R22. Access with accessType=Write from E17 to E14
R23. Access with accessType=Read from E21 to E20
R24. Access with accessType=Write from E24 to E20
