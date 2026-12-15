Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 29 elements and 29 relationships.
Title: Default View

Elements:
E1. Container "Действующие лица"
E2. BusinessActor "Производственный отдел" (inside E1)
E3. BusinessActor "Коммерческий отдел" (inside E1)
E4. BusinessActor "Юридический отдел" (inside E1)
E5. BusinessActor "Офис продаж" (inside E1)
E6. BusinessActor "Отдел кадров" (inside E1)
E7. BusinessActor "ИТ-Специалист" (inside E1)
E8. BusinessActor "Маркетолог" (inside E1)
E9. BusinessActor "Секретарь" (inside E1)
E10. Container "Основная деятельность"
E11. BusinessProcess "Прием звонков,коресподенции и посетителей" (inside E10)
E12. BusinessProcess "Аренда нежилых помещений в строящихся и построенных объектах" (inside E10)
E13. BusinessProcess "Прием на работу, управление кадровыми перемещениями, ведение кадров" (inside E10)
E14. BusinessProcess "Управление наполнением сайта" (inside E10)
E15. BusinessProcess "Реклама и продвижение ее" (inside E10)
E16. BusinessProcess "Строительство жилых многоэтажных домов, торговых и бизнес-центров" (inside E10)
E17. BusinessProcess "Продажа квартир и нежилых помещений" (inside E10)
E18. BusinessProcess "Выполнение функций управляющей компании жилых домов" (inside E10)
E19. Container "Вспомогательная деятельность"
E20. BusinessProcess "Прием платежей за оказанные услуги и проданные продукты" (inside E19)
E21. BusinessProcess "Оказание юридических услуг" (inside E19)
E22. BusinessProcess "Управление строительством жилых и нежилых помещений" (inside E19)
E23. BusinessProcess "Обеспечение безопасности объектов недвижимости" (inside E19)
E24. BusinessProcess "Поддержка функционирования ИТ инфраструктуры" (inside E19)
E25. Container "Информационные системы"
E26. ApplicationComponent "Система управления взаимоотношениями с клиентами" (inside E25)
E27. ApplicationComponent "Сайт компании" (inside E25)
E28. ApplicationComponent "Система управления персоналом" (inside E25)
E29. ApplicationComponent "Система управления финансами (copy)" (inside E25)

Relationships:
R1. Association from E4 to E12
R2. Association from E4 to E17
R3. Association from E2 to E16
R4. Association from E5 to E12
R5. Association from E5 to E17
R6. Association from E3 to E12
R7. Association from E3 to E17
R8. Association from E3 to E18
R9. Association from E3 to E16
R10. Association from E6 to E13
R11. Association from E7 to E14
R12. Association from E8 to E15
R13. Association from E9 to E11
R14. Triggering from E21 to E12
R15. Triggering from E21 to E17
R16. Triggering from E22 to E16
R17. Triggering from E20 to E12
R18. Triggering from E20 to E17
R19. Triggering from E23 to E18
R20. Triggering from E24 to E15
R21. Triggering from E24 to E11
R22. Triggering from E24 to E14
R23. Triggering from E26 to E11
R24. Triggering from E26 to E15
R25. Triggering from E27 to E14
R26. Triggering from E27 to E15
R27. Triggering from E28 to E13
R28. Triggering from E29 to E20
R29. Triggering from E29 to E21
