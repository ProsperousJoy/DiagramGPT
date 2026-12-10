Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 12 relationships.
Title: Toelichting e-factureren

Elements:
E1. BusinessService "e-Factureren Rijksoverheid"
E2. Constraint "Semantisch Model e-Factureren (SMeF)"
E3. Constraint "Peppol en SimplerInvoicing (e-Factureren)"
E4. Constraint "EN16931 / NL-CIUS (e-Factureren)"
E5. ApplicationComponent "Digipoort"
E6. ApplicationComponent "Ketenpartner-portaalcomponent"
E7. Constraint "UBL-OHNL (e-Factureren)"
E8. ApplicationComponent "Documentbeheercomponent"
E9. ApplicationComponent "Financieel component"
E10. ApplicationService "Uitwisselen van e-Facturen"

Relationships:
R1. Realization from E6 to E3 "Aanbevolen"
R2. Realization from E6 to E4 "Verplicht"
R3. Serving from E10 to E9
R4. Realization from E10 to E7
R5. Realization from E5 to E1
R6. Realization from E5 to E10
R7. Realization from E9 to E2 "Verplicht"
R8. Realization from E9 to E3 "Verplicht"
R9. Realization from E9 to E7 "Aanbevolen"
R10. Realization from E9 to E4 "Verplicht"
R11. Realization from E8 to E3 "Aanbevolen"
R12. Realization from E8 to E4 "Aanbevolen"
