Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 33 elemen dan 18 hubungan.
Judul: Default View

Elemen:
E1. Container "Финансы"
E2. Goal "Увеличение объема продаж" (di dalam E1)
E3. Goal "Снижение издержек" (di dalam E1)
E4. Goal "Расширение каналов продаж" (di dalam E2)
E5. Goal "Максимализацмия прибыли" (di dalam E1)
E6. Goal "Сокращение числа офисов" (di dalam E3)
E7. Container "Клиенты"
E8. Goal "Переориентация клиентов на обслуживание в онлайн формате" (di dalam E7)
E9. Goal "Уведичение кол-ва онлайн-сделок" (di dalam E8)
E10. Goal "Увеличение числа онлайн-бронирований" (di dalam E8)
E11. Label "% онлайн бронирований от общего числа" (di dalam E7)
E12. Goal "Увеличение доли на рынке аренды" (di dalam E7)
E13. Label "% на рынке аренды среди конкурентов" (di dalam E7)
E14. Goal "Повысить число объявлений по сдаче недвижимости" (di dalam E12)
E15. Goal "Повысить число сделок по аренде" (di dalam E12)
E16. Goal "Повышение осведомленности клиентов о характеристиках объектов недвижимости" (di dalam E8)
E17. Assessment "Высокие издержки на содержвание менеджеров и офисов" (di dalam E7)
E18. BusinessService "Сервис онлайн продаж" (di dalam E7)
E19. Requirement "Обеспечить продажи в онлайн" (di dalam E7)
E20. ApplicationComponent "Сайт" (di dalam E7)
E21. ApplicationService "Сервис онлайн продаж" (di dalam E7)
E22. Container "Внутренние процессы"
E23. Goal "Оптимизация процесса взаимодействия с клиентами" (di dalam E22)
E24. Label "% числа сделок без участия менеджера по продажам" (di dalam E22)
E25. Goal "Создание базы документации по объектам недвижимости" (di dalam E23)
E26. Goal "Визуализация информации по недвижимости" (di dalam E23)
E27. Goal "Сокращение числа менеджеров по продажам" (di dalam E23)
E28. Goal "Контроль взаимодействий клиентов с менеджерами по продажам" (di dalam E23)
E29. Container "Обучение и развитие"
E30. Goal "Разработка рекламной стратегии" (di dalam E29)
E31. Goal "Создать регламент взаимодействия с клиентами" (di dalam E29)
E32. Goal "Создание шаблонов для сбора статистики" (di dalam E29)
E33. Goal "Визуализация статистики" (di dalam E29)

Hubungan:
R1. Influence dari E2 ke E5
R2. Influence dari E3 ke E5
R3. Influence dari E8 ke E2
R4. Influence dari E8 ke E3
R5. Association dari E8 ke E17
R6. Influence dari E12 ke E2
R7. Line dari E11 ke E8
R8. Line dari E13 ke E12
R9. Realization dari E19 ke E8
R10. Realization dari E18 ke E19
R11. Realization dari E21 ke E19
R12. Realization dari E20 ke E21
R13. Line dari E23 ke E24
R14. Influence dari E26 ke E8
R15. Influence dari E25 ke E8
R16. Influence dari E31 ke E23
R17. Influence dari E32 ke E23
R18. Influence dari E33 ke E23
