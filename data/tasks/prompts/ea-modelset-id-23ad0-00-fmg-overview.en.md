Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 15 relationships.
Title: 00_fmg_overview

Elements:
E1. Container "tables"
E2. Artifact "fmg.balancesheetstatement"
E3. Artifact "fmg.quote"
E4. TechnologyFunction "fmg.analyze_fx"
E5. Artifact "fmg.cashflowstatement"
E6. Artifact "fmg.quote_eur"
E7. Artifact "fmg.companykeystats"
E8. Artifact "fmg.fx_eur"
E9. TechnologyFunction "fmg.update_edcbps_eur_with_fx_eur"
E10. TechnologyFunction "fmg.find_dataset"
E11. Artifact "fmg.edcbps_eur"
E12. Artifact "fmg.referencedata"
E13. TechnologyFunction "fmg.recreate_edbcs_eur_overview_from_edcbps_eur"
E14. Artifact "fmg.edcbps_eur_overview"
E15. Artifact "fmg.symbolslist"
E16. TechnologyFunction "fmg.update_referencedata_with_companykeystats"
E17. TechnologyFunction "fmg.update_overview_eur_with_companykeystats_and_fx_eur"
E18. Artifact "fmg.incomestatement"
E19. Artifact "fmg.overview_eur"
E20. TechnologyFunction "fmg.update_companykeystats_with_new_symbolslist_items"

Relationships:
R1. Access with accessType=Read from E10 to E19
R2. Access with accessType=Read from E10 to E14
R3. Access with accessType=Read from E20 to E15
R4. Access with accessType=Write from E20 to E7
R5. Access with accessType=Read from E9 to E2
R6. Access with accessType=Read from E9 to E5
R7. Access with accessType=Read from E9 to E18
R8. Access with accessType=Write from E9 to E11
R9. Access with accessType=Write from E13 to E14
R10. Access with accessType=Read from E13 to E11
R11. Access with accessType=Read from E17 to E8
R12. Access with accessType=Read from E17 to E7
R13. Access with accessType=Write from E17 to E19
R14. Access with accessType=Write from E16 to E12
R15. Access with accessType=Read from E16 to E7
