Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 18 relationships.
Title: Default View

Elements:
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

Relationships:
R1. Assignment from E9 to E5
R2. Composition from E9 to E10
R3. Serving from E15 to E16
R4. Flow from E14 to E13
R5. Serving from E6 to E9
R6. Serving from E10 to E16
R7. Assignment from E16 to E12
R8. Assignment from E16 to E22
R9. Assignment from E16 to E21
R10. Assignment from E16 to E19
R11. Specialization from E11 to E16
R12. Aggregation from E8 to E9
R13. Aggregation from E8 to E13
R14. Serving from E7 to E6
R15. Flow from E18 to E14
R16. Flow from E18 to E17
R17. Flow from E12 to E9
R18. Flow from E20 to E18
