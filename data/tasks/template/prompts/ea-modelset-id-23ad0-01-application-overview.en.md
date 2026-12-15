Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 0 relationships.
Title: 01_application_overview

Elements:
E1. Container "Basics"
E2. Container "update_annual_report_data"
E3. ApplicationComponent "update_symbols_list.py"
E4. ApplicationComponent "update_income_statement.py"
E5. ApplicationComponent "update_company_key_stats.py"
E6. ApplicationComponent "update_balance_sheet_statement.py"
E7. ApplicationComponent "insert_referencedata.py"
E8. ApplicationComponent "update_cash_flow_statement.py"
E9. Container "Update TimeSeries"
E10. Container "Streaming"
E11. ApplicationComponent "update_quote.py"
E12. ApplicationComponent "update_quote_stream.py"
E13. ApplicationComponent "update_fx.py" (inside E9)
E14. ApplicationComponent "update_fx_stream.py"

Relationships:
