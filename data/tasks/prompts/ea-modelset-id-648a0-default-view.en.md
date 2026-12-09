Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 33 elements and 18 relationships.
Title: Default View

Elements:
E1. Container "Финансы"
E2. Goal "Увеличение объема продаж" (inside E1)
E3. Goal "Снижение издержек" (inside E1)
E4. Goal "Расширение каналов продаж" (inside E2)
E5. Goal "Максимализацмия прибыли" (inside E1)
E6. Goal "Сокращение числа офисов" (inside E3)
E7. Container "Клиенты"
E8. Goal "Переориентация клиентов на обслуживание в онлайн формате" (inside E7)
E9. Goal "Уведичение кол-ва онлайн-сделок" (inside E8)
E10. Goal "Увеличение числа онлайн-бронирований" (inside E8)
E11. Label "% онлайн бронирований от общего числа" (inside E7)
E12. Goal "Увеличение доли на рынке аренды" (inside E7)
E13. Label "% на рынке аренды среди конкурентов" (inside E7)
E14. Goal "Повысить число объявлений по сдаче недвижимости" (inside E12)
E15. Goal "Повысить число сделок по аренде" (inside E12)
E16. Goal "Повышение осведомленности клиентов о характеристиках объектов недвижимости" (inside E8)
E17. Assessment "Высокие издержки на содержвание менеджеров и офисов" (inside E7)
E18. BusinessService "Сервис онлайн продаж" (inside E7)
E19. Requirement "Обеспечить продажи в онлайн" (inside E7)
E20. ApplicationComponent "Сайт" (inside E7)
E21. ApplicationService "Сервис онлайн продаж" (inside E7)
E22. Container "Внутренние процессы"
E23. Goal "Оптимизация процесса взаимодействия с клиентами" (inside E22)
E24. Label "% числа сделок без участия менеджера по продажам" (inside E22)
E25. Goal "Создание базы документации по объектам недвижимости" (inside E23)
E26. Goal "Визуализация информации по недвижимости" (inside E23)
E27. Goal "Сокращение числа менеджеров по продажам" (inside E23)
E28. Goal "Контроль взаимодействий клиентов с менеджерами по продажам" (inside E23)
E29. Container "Обучение и развитие"
E30. Goal "Разработка рекламной стратегии" (inside E29)
E31. Goal "Создать регламент взаимодействия с клиентами" (inside E29)
E32. Goal "Создание шаблонов для сбора статистики" (inside E29)
E33. Goal "Визуализация статистики" (inside E29)

Relationships:
R1. Influence from E2 to E5
R2. Influence from E3 to E5
R3. Influence from E8 to E2
R4. Influence from E8 to E3
R5. Association from E8 to E17
R6. Influence from E12 to E2
R7. Line from E11 to E8
R8. Line from E13 to E12
R9. Realization from E19 to E8
R10. Realization from E18 to E19
R11. Realization from E21 to E19
R12. Realization from E20 to E21
R13. Line from E23 to E24
R14. Influence from E26 to E8
R15. Influence from E25 to E8
R16. Influence from E31 to E23
R17. Influence from E32 to E23
R18. Influence from E33 to E23
