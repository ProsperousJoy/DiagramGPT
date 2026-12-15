Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 12 hubungan.
Judul: Toelichting e-factureren

Elemen:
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

Hubungan:
R1. Realization dari E6 ke E3 "Aanbevolen"
R2. Realization dari E6 ke E4 "Verplicht"
R3. Serving dari E10 ke E9
R4. Realization dari E10 ke E7
R5. Realization dari E5 ke E1
R6. Realization dari E5 ke E10
R7. Realization dari E9 ke E2 "Verplicht"
R8. Realization dari E9 ke E3 "Verplicht"
R9. Realization dari E9 ke E7 "Aanbevolen"
R10. Realization dari E9 ke E4 "Verplicht"
R11. Realization dari E8 ke E3 "Aanbevolen"
R12. Realization dari E8 ke E4 "Aanbevolen"
