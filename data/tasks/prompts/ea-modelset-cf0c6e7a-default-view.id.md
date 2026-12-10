Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 18 hubungan.
Judul: Default View

Elemen:
E1. ApplicationComponent "Application Component"
E2. ApplicationService "Application Service"
E3. ApplicationInterface "Application Interface"
E4. ApplicationCollaboration "Application Collaboration"
E5. ApplicationService "Guardar perfis de clientes"
E6. ApplicationInterface "BAIK-API"
E7. ApplicationService "GatewayBank"
E8. ApplicationCollaboration "Informação de Pagamentos"
E9. ApplicationComponent "BAIK-ERP"
E10. ApplicationInterface "Interface de Dados do Cliente"
E11. ApplicationComponent "BAIK-APP-PRO"
E12. ApplicationService "Feedback do Utilizador"
E13. ApplicationComponent "BAIK-TAXAÇÃO"
E14. ApplicationInterface "BAIK-MEDIAÇÃO"
E15. ApplicationComponent "BAIK-CRM"
E16. ApplicationComponent "BAIK-APP"
E17. ApplicationInterface "Interface de Monitorização da BICA"
E18. ApplicationComponent "BAIK-BICA-APP"
E19. ApplicationService "Registo no Serviço"
E20. ApplicationInterface "Interface de Levantamento e Devoluçao"
E21. ApplicationService "Alteração da Modalidade de Pagamento"
E22. ApplicationService "Consultar Histórico"

Hubungan:
R1. Assignment dari E9 ke E5
R2. Composition dari E9 ke E10
R3. Serving dari E15 ke E16
R4. Flow dari E14 ke E13
R5. Serving dari E6 ke E9
R6. Serving dari E10 ke E16
R7. Assignment dari E16 ke E12
R8. Assignment dari E16 ke E22
R9. Assignment dari E16 ke E21
R10. Assignment dari E16 ke E19
R11. Specialization dari E11 ke E16
R12. Aggregation dari E8 ke E9
R13. Aggregation dari E8 ke E13
R14. Serving dari E7 ke E6
R15. Flow dari E18 ke E14
R16. Flow dari E18 ke E17
R17. Flow dari E12 ke E9
R18. Flow dari E20 ke E18
