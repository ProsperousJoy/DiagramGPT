Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 24 elemen dan 20 hubungan.
Judul: Таск-трекер

Elemen:
E1. Product "Таск-трекер"
E2. BusinessInterface "Дашборд" (di dalam E1)
E3. BusinessService "Таск-трекер" (di dalam E1)
E4. BusinessObject "Задача (Таск-трекер)" (di dalam E3)
E5. BusinessObject "Сотрудник"
E6. BusinessObject "Исполнитель" (di dalam E4)
E7. BusinessObject "Роль" (di dalam E5)
E8. Representation "Задача" (di dalam E2)
E9. BusinessObject "Статус" (di dalam E4)
E10. BusinessRole "Сотрудники"
E11. BusinessEvent "Закрыть задачу" (di dalam E2)
E12. BusinessProcess "Закрытие задачи" (di dalam E3)
E13. BusinessEvent "Задача закрыта" (di dalam E3)
E14. BusinessRole "Менеджеры"
E15. BusinessEvent "Назначить задачу" (di dalam E2)
E16. BusinessProcess "Назначение задачи" (di dalam E3)
E17. BusinessEvent "Задача назначена" (di dalam E3)
E18. BusinessRole "Администраторы"
E19. BusinessFunction "Создание задачи"
E20. BusinessEvent "Создать задачу"
E21. BusinessEvent "Задача создана"
E22. BusinessProcess "Создание задачи" (di dalam E19)
E23. BusinessFunction "Закрытие задачи"
E24. BusinessFunction "Назначение задачи"

Hubungan:
R1. Triggering dari E16 ke E17
R2. Access dengan accessType=Write dari E16 ke E6
R3. Triggering dari E12 ke E13
R4. Access dengan accessType=Write dari E12 ke E9
R5. Triggering dari E15 ke E16
R6. Triggering dari E11 ke E12
R7. Association dari E8 ke E4
R8. Triggering dari E18 ke E15
R9. Triggering dari E10 ke E11
R10. Access dengan accessType=Read dari E10 ke E5
R11. Triggering dari E10 ke E20
R12. Composition dari E10 ke E18
R13. Composition dari E10 ke E14
R14. Access dengan accessType=Read dari E10 ke E8
R15. Triggering dari E14 ke E15
R16. Triggering dari E19 ke E21
R17. Realization dari E22 ke E3
R18. Access dengan accessType=Write dari E22 ke E6
R19. Access dengan accessType=Write dari E22 ke E9
R20. Triggering dari E20 ke E19
