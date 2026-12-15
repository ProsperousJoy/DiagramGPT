Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 10 relationships.
Title: Default View

Elements:
E1. BusinessActor "ООО Доставка"
E2. BusinessActor "Генеральный директор" (inside E1)
E3. BusinessActor "Директор по производству" (inside E1)
E4. BusinessActor "Спициалист по ИТ" (inside E1)
E5. BusinessActor "Главный бухгалтер" (inside E1)
E6. BusinessActor "Секретарь компании" (inside E1)
E7. BusinessActor "Отдел обслуживания" (inside E3)
E8. BusinessRole "Ответ на входящие телефонные звонки" (inside E1)
E9. BusinessActor "Начальник отдела обслуживания" (inside E7)
E10. BusinessRole "Доставка и вручение отправлений клиентам" (inside E1)
E11. BusinessActor "Курьеры (3 чел)" (inside E9)
E12. BusinessActor "Планировщики маршрутов" (inside E9)
E13. BusinessActor "Производственный отдел" (inside E3)
E14. BusinessActor "Начальник производственного отдела" (inside E13)
E15. BusinessRole "Обработка заказов" (inside E1)
E16. BusinessActor "Специалисты по приему и выдаче отправлений (3 чел)" (inside E14)
E17. BusinessActor "Отдел сортировки" (inside E3)
E18. BusinessRole "Ведение бухгалтерсого учета" (inside E1)
E19. BusinessActor "Начальник отдела сортировки" (inside E17)
E20. BusinessRole "Прием отправлений и сортировка" (inside E1)
E21. BusinessActor "Сотрудники (2 чел)" (inside E19)
E22. BusinessRole "Тех поддержка компании" (inside E1)

Relationships:
R1. Association from E7 to E10
R2. Association from E4 to E22
R3. Association from E2 to E4
R4. Association from E2 to E3
R5. Association from E2 to E5
R6. Association from E2 to E6
R7. Association from E6 to E8
R8. Association from E15 to E13
R9. Association from E20 to E17
R10. Association from E18 to E5
