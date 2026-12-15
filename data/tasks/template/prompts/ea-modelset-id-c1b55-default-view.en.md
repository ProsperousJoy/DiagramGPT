Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 28 elements and 19 relationships.
Title: Default View

Elements:
E1. Container "Финансы"
E2. Goal "Увеличить объем продаж" (inside E1)
E3. Goal "Максимизация прибыли" (inside E1)
E4. Goal "Сократить издержки" (inside E1)
E5. Container "Клиенты"
E6. Label "% положительных отзывов об обслуживании клиентов (опрос сразу после обслуживания)" (inside E5)
E7. Label "% заявок, поданных через сайт от общего числа заявок" (inside E5)
E8. Label "% положительных отзывов о компании в Google/Yandex" (inside E5)
E9. Goal "Повысить удовлетворенность клиентов" (inside E5)
E10. Goal "Переориентация клиентов на обслуживание на сайте" (inside E5)
E11. Goal "Повысить качество обслуживания клиентов" (inside E5)
E12. Container "Внутренние процессы"
E13. Goal "Автоматизация управления техобслуживанием" (inside E12)
E14. Goal "Реализация процесса архивации переписки в ЛК сайта оператора с клиентом в ходе решения вопроса" (inside E12)
E15. Goal "Преобразование всех функций колл-центра в функции ЛК сайта" (inside E12)
E16. Label "Реализация бейкапов переписок, хранение не менее 90 дней" (inside E12)
E17. Goal "Контроль персонала" (inside E13)
E18. Goal "Контроль исполения" (inside E13)
E19. Goal "Оптимизация ремонта и технитческого обслуживания" (inside E13)
E20. Goal "Сокращение издержек" (inside E13)
E21. Container "Обучение и развитие"
E22. Goal "Планирование" (inside E21)
E23. Goal "Визуализация статистических данных для работы с отчетами" (inside E21)
E24. Goal "Создание собственного складского помещения" (inside E21)
E25. Goal "Прозрачность процесса контроля за коммуникациями" (inside E21)
E26. Label "Аренда/постройка не менее 100 м2 помещения" (inside E21)
E27. ApplicationComponent "Сервис архивации данных" (inside E21)
E28. ApplicationComponent "Сервис по оперативной отчетности и визуализации данных" (inside E21)

Relationships:
R1. Influence from E2 to E3
R2. Influence from E4 to E3
R3. Influence from E9 to E2
R4. Influence from E11 to E9
R5. Influence from E10 to E4
R6. Influence from E10 to E11
R7. Line from E10 to E7
R8. Line from E8 to E9
R9. Line from E6 to E11
R10. Influence from E14 to E11
R11. Line from E14 to E16
R12. Influence from E15 to E10
R13. Influence from E13 to E10
R14. Influence from E23 to E19
R15. Influence from E25 to E14
R16. Influence from E24 to E20
R17. Line from E24 to E26
R18. Realization from E27 to E25
R19. Realization from E28 to E23
