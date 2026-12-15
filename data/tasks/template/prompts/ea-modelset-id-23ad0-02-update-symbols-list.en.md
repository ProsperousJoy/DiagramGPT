Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 15 relationships.
Title: 02_update_symbols_list

Elements:
E1. ApplicationComponent "update_symbols_list.py"
E2. ApplicationComponent "getApiKey.py"
E3. ApplicationFunction "getApiKey" (inside E1)
E4. Artifact "fin_suite4.log"
E5. ApplicationComponent "writeLog.py"
E6. ApplicationFunction "writeLog" (inside E1)
E7. ApplicationComponent "financial_modeling_prep.py"
E8. ApplicationFunction "get_symbols_list" (inside E1)
E9. ApplicationComponent "investment_db.py"
E10. ApplicationFunction "put_symbols_list_checked" (inside E1)
E11. ApplicationFunction "put_symbols_list" (inside E1)
E12. Artifact "fmg.symbolslist"
E13. ApplicationFunction "put_symbols_list_updated" (inside E1)

Relationships:
R1. Access with accessType=Write from E1 to E4
R2. Access with accessType=Write from E1 to E12
R3. Access with accessType=Write from E10 to E12
R4. Access with accessType=Write from E11 to E12
R5. Access with accessType=Write from E13 to E12
R6. Assignment from E9 to E11
R7. Assignment from E9 to E10
R8. Assignment from E9 to E13
R9. Serving from E9 to E1
R10. Assignment from E5 to E6
R11. Serving from E5 to E1
R12. Assignment from E2 to E3
R13. Serving from E2 to E1
R14. Assignment from E7 to E8
R15. Serving from E7 to E1
