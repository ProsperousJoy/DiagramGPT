Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 18 relationships.
Title: 05_update_annual_report_data

Elements:
E1. ApplicationComponent "update_income_statement.py"
E2. ApplicationComponent "update_balance_sheet_statement.py"
E3. ApplicationComponent "update_cash_flow_statement.py"
E4. ApplicationComponent "getApiKey.py"
E5. ApplicationFunction "getApiKey" (inside E1)
E6. ApplicationComponent "writeLog.py"
E7. ApplicationFunction "writeLog" (inside E1)
E8. Artifact "fin_suite4.log"
E9. ApplicationFunction "get_company_key_stats_overview" (inside E1)
E10. Artifact "fmg.companykeystats"
E11. ApplicationComponent "financial_modeling_prep.py"
E12. ApplicationFunction "get_income_statement" (inside E1)
E13. ApplicationComponent "investment_db.py"
E14. ApplicationFunction "put_symbol_checked" (inside E1)
E15. Artifact "fmg.incomestatement"
E16. Artifact "fmg.balancesheetstatement"
E17. Artifact "fmg.cashflowstatement"
E18. ApplicationFunction "put_dict_list_to_table" (inside E1)
E19. ApplicationFunction "put_symbol_updated" (inside E1)

Relationships:
R1. Assignment from E4 to E5
R2. Serving from E4 to E1
R3. Assignment from E6 to E7
R4. Serving from E6 to E1
R5. Assignment from E11 to E12
R6. Serving from E11 to E1
R7. Assignment from E13 to E9
R8. Assignment from E13 to E14
R9. Assignment from E13 to E18
R10. Assignment from E13 to E19
R11. Serving from E13 to E1
R12. Access with accessType=Write from E1 to E8
R13. Access with accessType=Write from E1 to E15
R14. Access with accessType=Read from E9 to E10
R15. Access with accessType=Write from E2 to E8
R16. Access with accessType=Write from E2 to E16
R17. Access with accessType=Write from E3 to E8
R18. Access with accessType=Write from E3 to E17
