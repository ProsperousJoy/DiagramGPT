Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 21 relationships.
Title: Processos

Elements:
E1. Product "PICKTRU"
E2. Contract "Celebração de Contrato"
E3. BusinessService "Serviço de Registo"
E4. BusinessService "Serviço de Notificação"
E5. BusinessService "Serviço de Instalação"
E6. BusinessService "Serviço de Alteração"
E7. BusinessRole "Cliente"
E8. BusinessEvent "Evento Relevante no Loja"
E9. BusinessProcess "P-SIGN"
E10. BusinessEvent "Receber Descrição do Cliente"
E11. BusinessProcess "P-SET"
E12. BusinessEvent "Receber Plano de Trabalhos"
E13. BusinessProcess "P-ON"
E14. BusinessEvent "Ser Contactado pelo Cliente"
E15. BusinessProcess "P-GO"
E16. BusinessRole "Negociante"
E17. ApplicationService "Serviço de Notificação de Eventos"
E18. BusinessCollaboration "Equipa de Instalação"
E19. BusinessCollaboration "Equipa de Hardware e Software"
E20. ApplicationInterface "Interface STORE/RUN"

Relationships:
R1. Realization from E9 to E3
R2. Assignment from E16 to E9
R3. Triggering from E14 to E9
R4. Realization from E15 to E4
R5. Serving from E15 to E7
R6. Triggering from E10 to E11
R7. Realization from E11 to E5
R8. Realization from E13 to E6
R9. Triggering from E12 to E13
R10. Assignment from E7 to E9
R11. Assignment from E7 to E13
R12. Assignment from E7 to E11
R13. Aggregation from E1 to E6
R14. Aggregation from E1 to E2
R15. Aggregation from E1 to E4
R16. Aggregation from E1 to E5
R17. Aggregation from E1 to E3
R18. Assignment from E20 to E17
R19. Serving from E17 to E15
R20. Assignment from E18 to E11
R21. Assignment from E19 to E13
