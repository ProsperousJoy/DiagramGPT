Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 12 relationships.
Title: financial_modeling_prep.py

Elements:
E1. ApplicationComponent "json"
E2. ApplicationComponent "financial_modeling_prep.py"
E3. ApplicationFunction "get_symbols_list" (inside E2)
E4. ApplicationFunction "get_jsonparsed_data" (inside E2)
E5. ApplicationFunction "get_company_key_stats" (inside E2)
E6. ApplicationComponent "certifi"
E7. ApplicationComponent "urllib"
E8. ApplicationFunction "get_fx_eur" (inside E2)
E9. ApplicationFunction "get_financial_statement" (inside E2)
E10. ApplicationFunction "get_quote" (inside E2)
E11. ApplicationFunction "get_balance_sheet_statement" (inside E2)
E12. ApplicationFunction "get_quote_serie" (inside E2)
E13. ApplicationFunction "get_cash_flow_statement" (inside E2)
E14. ApplicationFunction "get_income_statement" (inside E2)

Relationships:
R1. Serving from E4 to E8
R2. Serving from E4 to E12
R3. Serving from E4 to E9
R4. Serving from E4 to E3
R5. Serving from E4 to E5
R6. Serving from E4 to E14
R7. Serving from E4 to E11
R8. Serving from E4 to E13
R9. Serving from E4 to E10
R10. Serving from E1 to E2
R11. Serving from E6 to E2
R12. Serving from E7 to E2
