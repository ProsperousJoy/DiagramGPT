Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 32 elements and 27 relationships.
Title: Default View

Elements:
E1. Product "Таск-трекер"
E2. BusinessService "Таск-трекер" (inside E1)
E3. BusinessObject "Задача (Таск-трекер)" (inside E2)
E4. BusinessObject "Сотрудник"
E5. BusinessObject "Исполнитель" (inside E3)
E6. BusinessObject "Роль" (inside E4)
E7. BusinessObject "Статус" (inside E3)
E8. BusinessInterface "Дашборд" (inside E1)
E9. BusinessEvent "Создать задачу" (inside E8)
E10. BusinessProcess "Создание задачи" (inside E2)
E11. BusinessEvent "Задача создана" (inside E2)
E12. BusinessRole "Сотрудники"
E13. BusinessEvent "Закрыть задачу" (inside E8)
E14. BusinessProcess "Закрытие задачи" (inside E2)
E15. BusinessEvent "Задача закрыта" (inside E2)
E16. BusinessRole "Менеджеры"
E17. BusinessEvent "Назначить задачу" (inside E8)
E18. BusinessProcess "Назначение задачи" (inside E2)
E19. BusinessEvent "Задача назначена" (inside E2)
E20. BusinessRole "Администраторы"
E21. BusinessObject "Задача (Аккаунтинг)"
E22. BusinessObject "Стоимость" (inside E21)
E23. BusinessEvent "Назначить цену"
E24. BusinessProcess "Назначение цены"
E25. BusinessObject "Счет"
E26. BusinessObject "Владелец счета" (inside E25)
E27. BusinessProcess "Списание стоимости задачи"
E28. BusinessEvent "Списать стоимость задачи"
E29. BusinessObject "Аудитлог счета" (inside E25)
E30. BusinessObject "Баланс счета" (inside E25)
E31. BusinessEvent "Начислить стоимость задачи"
E32. BusinessProcess "Начисление стоимости задачи"

Relationships:
R1. Triggering from E18 to E19
R2. Access with accessType=Write from E18 to E5
R3. Triggering from E14 to E15
R4. Access with accessType=Write from E14 to E7
R5. Access with accessType=Write from E10 to E5
R6. Access with accessType=Write from E10 to E7
R7. Triggering from E17 to E18
R8. Triggering from E13 to E14
R9. Triggering from E11 to E23
R10. Access with accessType=Write from E24 to E22
R11. Triggering from E23 to E24
R12. Triggering from E20 to E17
R13. Triggering from E12 to E13
R14. Access with accessType=Read from E12 to E4
R15. Triggering from E12 to E9
R16. Composition from E12 to E20
R17. Composition from E12 to E16
R18. Triggering from E16 to E17
R19. Association from E30 to E29
R20. Triggering from E19 to E28
R21. Triggering from E28 to E27
R22. Access with accessType=Read from E27 to E22
R23. Access with accessType=Write from E27 to E29
R24. Triggering from E15 to E31
R25. Triggering from E31 to E32
R26. Access with accessType=Read from E32 to E22
R27. Access with accessType=Write from E32 to E29
