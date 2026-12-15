Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 32 elemen dan 27 hubungan.
Judul: Default View

Elemen:
E1. Product "Таск-трекер"
E2. BusinessService "Таск-трекер" (di dalam E1)
E3. BusinessObject "Задача (Таск-трекер)" (di dalam E2)
E4. BusinessObject "Сотрудник"
E5. BusinessObject "Исполнитель" (di dalam E3)
E6. BusinessObject "Роль" (di dalam E4)
E7. BusinessObject "Статус" (di dalam E3)
E8. BusinessInterface "Дашборд" (di dalam E1)
E9. BusinessEvent "Создать задачу" (di dalam E8)
E10. BusinessProcess "Создание задачи" (di dalam E2)
E11. BusinessEvent "Задача создана" (di dalam E2)
E12. BusinessRole "Сотрудники"
E13. BusinessEvent "Закрыть задачу" (di dalam E8)
E14. BusinessProcess "Закрытие задачи" (di dalam E2)
E15. BusinessEvent "Задача закрыта" (di dalam E2)
E16. BusinessRole "Менеджеры"
E17. BusinessEvent "Назначить задачу" (di dalam E8)
E18. BusinessProcess "Назначение задачи" (di dalam E2)
E19. BusinessEvent "Задача назначена" (di dalam E2)
E20. BusinessRole "Администраторы"
E21. BusinessObject "Задача (Аккаунтинг)"
E22. BusinessObject "Стоимость" (di dalam E21)
E23. BusinessEvent "Назначить цену"
E24. BusinessProcess "Назначение цены"
E25. BusinessObject "Счет"
E26. BusinessObject "Владелец счета" (di dalam E25)
E27. BusinessProcess "Списание стоимости задачи"
E28. BusinessEvent "Списать стоимость задачи"
E29. BusinessObject "Аудитлог счета" (di dalam E25)
E30. BusinessObject "Баланс счета" (di dalam E25)
E31. BusinessEvent "Начислить стоимость задачи"
E32. BusinessProcess "Начисление стоимости задачи"

Hubungan:
R1. Triggering dari E18 ke E19
R2. Access dengan accessType=Write dari E18 ke E5
R3. Triggering dari E14 ke E15
R4. Access dengan accessType=Write dari E14 ke E7
R5. Access dengan accessType=Write dari E10 ke E5
R6. Access dengan accessType=Write dari E10 ke E7
R7. Triggering dari E17 ke E18
R8. Triggering dari E13 ke E14
R9. Triggering dari E11 ke E23
R10. Access dengan accessType=Write dari E24 ke E22
R11. Triggering dari E23 ke E24
R12. Triggering dari E20 ke E17
R13. Triggering dari E12 ke E13
R14. Access dengan accessType=Read dari E12 ke E4
R15. Triggering dari E12 ke E9
R16. Composition dari E12 ke E20
R17. Composition dari E12 ke E16
R18. Triggering dari E16 ke E17
R19. Association dari E30 ke E29
R20. Triggering dari E19 ke E28
R21. Triggering dari E28 ke E27
R22. Access dengan accessType=Read dari E27 ke E22
R23. Access dengan accessType=Write dari E27 ke E29
R24. Triggering dari E15 ke E31
R25. Triggering dari E31 ke E32
R26. Access dengan accessType=Read dari E32 ke E22
R27. Access dengan accessType=Write dari E32 ke E29
