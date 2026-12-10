Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 13 relationships.
Title: SWC beheerview TR

Elements:
E1. Constraint "STTR - Toepasbare Regels"
E2. Constraint "Toepasbare Regels aanleveren ebMS-standaard"
E3. Constraint "Samengestelde registratie toepasbare regels services API-standaard"
E4. Constraint "Toepasbare Regels verifiëren API-standaard"
E5. Constraint "Omgevingsoverleg configuratie beheren API-standaard"
E6. Constraint "Behandeldienst configuratie beheren API-standaard"
E7. ApplicationInterface "Toepasbare Regels aanleveren ebMS"
E8. ApplicationInterface "Samengestelde Registratie Toepasbare Regels Services API"
E9. ApplicationInterface "Toepasbare Regels verifiëren API"
E10. ApplicationInterface "Omgevingsoverleg configuratie beheren API"
E11. ApplicationInterface "Behandeldienst configuratie beheren API"
E12. ApplicationComponent "Toepasbare regelscomponent"
E13. ApplicationService "Ondersteunen beheer toepasbare regels" (inside E12)
E14. ApplicationInterface "Regels bij activiteiten API"
E15. Constraint "Regels bij activiteiten API-standaard"

Relationships:
R1. Realization from E8 to E3
R2. Serving from E8 to E12 "Aanbevolen"
R3. Serving from E7 to E12 "Verplicht"
R4. Realization from E7 to E2
R5. Realization from E7 to E1 "Verplicht"
R6. Serving from E9 to E12 "Aanbevolen"
R7. Realization from E9 to E4
R8. Realization from E11 to E6
R9. Serving from E11 to E12 "Verplicht"
R10. Realization from E14 to E15 "Aanbevolen"
R11. Serving from E14 to E12 "Aanbevolen"
R12. Realization from E10 to E5
R13. Serving from E10 to E12 "Verplicht"
