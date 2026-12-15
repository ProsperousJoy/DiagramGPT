Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 17 relationships.
Title: 03_update_company_key_stats

Elements:
E1. ApplicationComponent "update_company_key_stats.py"
E2. ApplicationComponent "getApiKey.py"
E3. ApplicationFunction "getApiKey" (inside E1)
E4. Artifact "fin_suite4.log"
E5. ApplicationComponent "writeLog.py"
E6. ApplicationFunction "writeLog" (inside E1)
E7. ApplicationFunction "get_company_key_stats_overview" (inside E1)
E8. ApplicationComponent "investment_db.py"
E9. ApplicationFunction "get_company_key_stats" (inside E1)
E10. ApplicationComponent "financial_modeling_prep.py"
E11. ApplicationFunction "put_company_key_stats_checked" (inside E1)
E12. Artifact "fmg.companykeystats"
E13. ApplicationFunction "put_company_key_stats" (inside E1)
E14. ApplicationFunction "put_company_key_stats_updated" (inside E1)

Relationships:
R1. Access with accessType=Write from E1 to E4
R2. Access with accessType=ReadWrite from E1 to E12
R3. Access with accessType=Read from E7 to E12
R4. Access with accessType=Write from E11 to E12
R5. Access with accessType=Write from E13 to E12
R6. Access with accessType=Write from E14 to E12
R7. Assignment from E10 to E9
R8. Serving from E10 to E1
R9. Assignment from E8 to E7
R10. Assignment from E8 to E11
R11. Assignment from E8 to E13
R12. Assignment from E8 to E14
R13. Serving from E8 to E1
R14. Assignment from E5 to E6
R15. Serving from E5 to E1
R16. Assignment from E2 to E3
R17. Serving from E2 to E1
