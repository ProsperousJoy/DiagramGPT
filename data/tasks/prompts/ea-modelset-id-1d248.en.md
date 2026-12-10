Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 24 elements and 20 relationships.
Title: Таск-трекер

Elements:
E1. Product "Таск-трекер"
E2. BusinessInterface "Дашборд" (inside E1)
E3. BusinessService "Таск-трекер" (inside E1)
E4. BusinessObject "Задача (Таск-трекер)" (inside E3)
E5. BusinessObject "Сотрудник"
E6. BusinessObject "Исполнитель" (inside E4)
E7. BusinessObject "Роль" (inside E5)
E8. Representation "Задача" (inside E2)
E9. BusinessObject "Статус" (inside E4)
E10. BusinessRole "Сотрудники"
E11. BusinessEvent "Закрыть задачу" (inside E2)
E12. BusinessProcess "Закрытие задачи" (inside E3)
E13. BusinessEvent "Задача закрыта" (inside E3)
E14. BusinessRole "Менеджеры"
E15. BusinessEvent "Назначить задачу" (inside E2)
E16. BusinessProcess "Назначение задачи" (inside E3)
E17. BusinessEvent "Задача назначена" (inside E3)
E18. BusinessRole "Администраторы"
E19. BusinessFunction "Создание задачи"
E20. BusinessEvent "Создать задачу"
E21. BusinessEvent "Задача создана"
E22. BusinessProcess "Создание задачи" (inside E19)
E23. BusinessFunction "Закрытие задачи"
E24. BusinessFunction "Назначение задачи"

Relationships:
R1. Triggering from E16 to E17
R2. Access with accessType=Write from E16 to E6
R3. Triggering from E12 to E13
R4. Access with accessType=Write from E12 to E9
R5. Triggering from E15 to E16
R6. Triggering from E11 to E12
R7. Association from E8 to E4
R8. Triggering from E18 to E15
R9. Triggering from E10 to E11
R10. Access with accessType=Read from E10 to E5
R11. Triggering from E10 to E20
R12. Composition from E10 to E18
R13. Composition from E10 to E14
R14. Access with accessType=Read from E10 to E8
R15. Triggering from E14 to E15
R16. Triggering from E19 to E21
R17. Realization from E22 to E3
R18. Access with accessType=Write from E22 to E6
R19. Access with accessType=Write from E22 to E9
R20. Triggering from E20 to E19
