Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 21 hubungan.
Judul: Processos

Elemen:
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

Hubungan:
R1. Realization dari E9 ke E3
R2. Assignment dari E16 ke E9
R3. Triggering dari E14 ke E9
R4. Realization dari E15 ke E4
R5. Serving dari E15 ke E7
R6. Triggering dari E10 ke E11
R7. Realization dari E11 ke E5
R8. Realization dari E13 ke E6
R9. Triggering dari E12 ke E13
R10. Assignment dari E7 ke E9
R11. Assignment dari E7 ke E13
R12. Assignment dari E7 ke E11
R13. Aggregation dari E1 ke E6
R14. Aggregation dari E1 ke E2
R15. Aggregation dari E1 ke E4
R16. Aggregation dari E1 ke E5
R17. Aggregation dari E1 ke E3
R18. Assignment dari E20 ke E17
R19. Serving dari E17 ke E15
R20. Assignment dari E18 ke E11
R21. Assignment dari E19 ke E13
