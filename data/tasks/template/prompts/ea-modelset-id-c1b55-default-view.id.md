Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 28 elemen dan 19 hubungan.
Judul: Default View

Elemen:
E1. Container "Финансы"
E2. Goal "Увеличить объем продаж" (di dalam E1)
E3. Goal "Максимизация прибыли" (di dalam E1)
E4. Goal "Сократить издержки" (di dalam E1)
E5. Container "Клиенты"
E6. Label "% положительных отзывов об обслуживании клиентов (опрос сразу после обслуживания)" (di dalam E5)
E7. Label "% заявок, поданных через сайт от общего числа заявок" (di dalam E5)
E8. Label "% положительных отзывов о компании в Google/Yandex" (di dalam E5)
E9. Goal "Повысить удовлетворенность клиентов" (di dalam E5)
E10. Goal "Переориентация клиентов на обслуживание на сайте" (di dalam E5)
E11. Goal "Повысить качество обслуживания клиентов" (di dalam E5)
E12. Container "Внутренние процессы"
E13. Goal "Автоматизация управления техобслуживанием" (di dalam E12)
E14. Goal "Реализация процесса архивации переписки в ЛК сайта оператора с клиентом в ходе решения вопроса" (di dalam E12)
E15. Goal "Преобразование всех функций колл-центра в функции ЛК сайта" (di dalam E12)
E16. Label "Реализация бейкапов переписок, хранение не менее 90 дней" (di dalam E12)
E17. Goal "Контроль персонала" (di dalam E13)
E18. Goal "Контроль исполения" (di dalam E13)
E19. Goal "Оптимизация ремонта и технитческого обслуживания" (di dalam E13)
E20. Goal "Сокращение издержек" (di dalam E13)
E21. Container "Обучение и развитие"
E22. Goal "Планирование" (di dalam E21)
E23. Goal "Визуализация статистических данных для работы с отчетами" (di dalam E21)
E24. Goal "Создание собственного складского помещения" (di dalam E21)
E25. Goal "Прозрачность процесса контроля за коммуникациями" (di dalam E21)
E26. Label "Аренда/постройка не менее 100 м2 помещения" (di dalam E21)
E27. ApplicationComponent "Сервис архивации данных" (di dalam E21)
E28. ApplicationComponent "Сервис по оперативной отчетности и визуализации данных" (di dalam E21)

Hubungan:
R1. Influence dari E2 ke E3
R2. Influence dari E4 ke E3
R3. Influence dari E9 ke E2
R4. Influence dari E11 ke E9
R5. Influence dari E10 ke E4
R6. Influence dari E10 ke E11
R7. Line dari E10 ke E7
R8. Line dari E8 ke E9
R9. Line dari E6 ke E11
R10. Influence dari E14 ke E11
R11. Line dari E14 ke E16
R12. Influence dari E15 ke E10
R13. Influence dari E13 ke E10
R14. Influence dari E23 ke E19
R15. Influence dari E25 ke E14
R16. Influence dari E24 ke E20
R17. Line dari E24 ke E26
R18. Realization dari E27 ke E25
R19. Realization dari E28 ke E23
