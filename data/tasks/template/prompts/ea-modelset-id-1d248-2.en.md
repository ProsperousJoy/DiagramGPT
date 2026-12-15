Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 12 relationships.
Title: Аккаунтинг

Elements:
E1. BusinessObject "Задача (Аккаунтинг)"
E2. BusinessObject "Стоимость" (inside E1)
E3. BusinessEvent "Задача создана"
E4. BusinessEvent "Назначить цену"
E5. BusinessProcess "Назначение цены"
E6. BusinessObject "Счет"
E7. BusinessObject "Владелец счета" (inside E6)
E8. BusinessProcess "Списание стоимости задачи"
E9. BusinessEvent "Списать стоимость задачи"
E10. BusinessEvent "Задача назначена"
E11. BusinessObject "Аудитлог счета" (inside E6)
E12. BusinessObject "Баланс счета" (inside E6)
E13. BusinessEvent "Задача закрыта"
E14. BusinessEvent "Начислить стоимость задачи"
E15. BusinessProcess "Начисление стоимости задачи"

Relationships:
R1. Triggering from E3 to E4
R2. Access with accessType=Write from E5 to E2
R3. Triggering from E4 to E5
R4. Association from E12 to E11
R5. Triggering from E10 to E9
R6. Triggering from E9 to E8
R7. Access with accessType=Read from E8 to E2
R8. Access with accessType=Write from E8 to E11
R9. Triggering from E13 to E14
R10. Triggering from E14 to E15
R11. Access with accessType=Read from E15 to E2
R12. Access with accessType=Write from E15 to E11
