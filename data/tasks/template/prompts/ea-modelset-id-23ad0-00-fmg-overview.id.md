Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 15 hubungan.
Judul: 00_fmg_overview

Elemen:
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

Hubungan:
R1. Access dengan accessType=Read dari E10 ke E19
R2. Access dengan accessType=Read dari E10 ke E14
R3. Access dengan accessType=Read dari E20 ke E15
R4. Access dengan accessType=Write dari E20 ke E7
R5. Access dengan accessType=Read dari E9 ke E2
R6. Access dengan accessType=Read dari E9 ke E5
R7. Access dengan accessType=Read dari E9 ke E18
R8. Access dengan accessType=Write dari E9 ke E11
R9. Access dengan accessType=Write dari E13 ke E14
R10. Access dengan accessType=Read dari E13 ke E11
R11. Access dengan accessType=Read dari E17 ke E8
R12. Access dengan accessType=Read dari E17 ke E7
R13. Access dengan accessType=Write dari E17 ke E19
R14. Access dengan accessType=Write dari E16 ke E12
R15. Access dengan accessType=Read dari E16 ke E7
