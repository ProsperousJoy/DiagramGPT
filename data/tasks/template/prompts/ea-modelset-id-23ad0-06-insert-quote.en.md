Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 10 relationships.
Title: 06_insert_quote

Elements:
E1. ApplicationComponent "update_quote.py"
E2. ApplicationComponent "getApiKey.py"
E3. ApplicationFunction "getApiKey" (inside E1)
E4. Artifact "fin_suite4.log"
E5. ApplicationComponent "writeLog.py"
E6. ApplicationFunction "writeLog" (inside E1)
E7. ApplicationComponent "investment_db.py"
E8. ApplicationFunction "get_quote_to_insert" (inside E1)
E9. Artifact "fmg.referencedata"
E10. ApplicationComponent "financial_modeling_prep.py"
E11. ApplicationFunction "get_quote_serie" (inside E1)
E12. Artifact "fmg.quote"
E13. ApplicationFunction "put_dict_list_to_table" (inside E1)
E14. ApplicationFunction "set_quote_to_stream_only" (inside E1)

Relationships:
R1. Access with accessType=Write from E1 to E4
R2. Access with accessType=Write from E1 to E12
R3. Access with accessType=Read from E8 to E9
R4. Access with accessType=Write from E14 to E9
R5. Assignment from E7 to E13
R6. Assignment from E7 to E14
R7. Assignment from E7 to E8
R8. Assignment from E10 to E11
R9. Assignment from E2 to E3
R10. Assignment from E5 to E6
