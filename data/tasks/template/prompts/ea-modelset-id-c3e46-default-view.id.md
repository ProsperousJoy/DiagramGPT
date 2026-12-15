Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 10 hubungan.
Judul: Default View

Elemen:
E1. BusinessActor "ООО Доставка"
E2. BusinessActor "Генеральный директор" (di dalam E1)
E3. BusinessActor "Директор по производству" (di dalam E1)
E4. BusinessActor "Спициалист по ИТ" (di dalam E1)
E5. BusinessActor "Главный бухгалтер" (di dalam E1)
E6. BusinessActor "Секретарь компании" (di dalam E1)
E7. BusinessActor "Отдел обслуживания" (di dalam E3)
E8. BusinessRole "Ответ на входящие телефонные звонки" (di dalam E1)
E9. BusinessActor "Начальник отдела обслуживания" (di dalam E7)
E10. BusinessRole "Доставка и вручение отправлений клиентам" (di dalam E1)
E11. BusinessActor "Курьеры (3 чел)" (di dalam E9)
E12. BusinessActor "Планировщики маршрутов" (di dalam E9)
E13. BusinessActor "Производственный отдел" (di dalam E3)
E14. BusinessActor "Начальник производственного отдела" (di dalam E13)
E15. BusinessRole "Обработка заказов" (di dalam E1)
E16. BusinessActor "Специалисты по приему и выдаче отправлений (3 чел)" (di dalam E14)
E17. BusinessActor "Отдел сортировки" (di dalam E3)
E18. BusinessRole "Ведение бухгалтерсого учета" (di dalam E1)
E19. BusinessActor "Начальник отдела сортировки" (di dalam E17)
E20. BusinessRole "Прием отправлений и сортировка" (di dalam E1)
E21. BusinessActor "Сотрудники (2 чел)" (di dalam E19)
E22. BusinessRole "Тех поддержка компании" (di dalam E1)

Hubungan:
R1. Association dari E7 ke E10
R2. Association dari E4 ke E22
R3. Association dari E2 ke E4
R4. Association dari E2 ke E3
R5. Association dari E2 ke E5
R6. Association dari E2 ke E6
R7. Association dari E6 ke E8
R8. Association dari E15 ke E13
R9. Association dari E20 ke E17
R10. Association dari E18 ke E5
