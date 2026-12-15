Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 29 hubungan.
Judul: Default View

Elemen:
E1. Container "Действующие лица"
E2. BusinessActor "Производственный отдел" (di dalam E1)
E3. BusinessActor "Коммерческий отдел" (di dalam E1)
E4. BusinessActor "Юридический отдел" (di dalam E1)
E5. BusinessActor "Офис продаж" (di dalam E1)
E6. BusinessActor "Отдел кадров" (di dalam E1)
E7. BusinessActor "ИТ-Специалист" (di dalam E1)
E8. BusinessActor "Маркетолог" (di dalam E1)
E9. BusinessActor "Секретарь" (di dalam E1)
E10. Container "Основная деятельность"
E11. BusinessProcess "Прием звонков,коресподенции и посетителей" (di dalam E10)
E12. BusinessProcess "Аренда нежилых помещений в строящихся и построенных объектах" (di dalam E10)
E13. BusinessProcess "Прием на работу, управление кадровыми перемещениями, ведение кадров" (di dalam E10)
E14. BusinessProcess "Управление наполнением сайта" (di dalam E10)
E15. BusinessProcess "Реклама и продвижение ее" (di dalam E10)
E16. BusinessProcess "Строительство жилых многоэтажных домов, торговых и бизнес-центров" (di dalam E10)
E17. BusinessProcess "Продажа квартир и нежилых помещений" (di dalam E10)
E18. BusinessProcess "Выполнение функций управляющей компании жилых домов" (di dalam E10)
E19. Container "Вспомогательная деятельность"
E20. BusinessProcess "Прием платежей за оказанные услуги и проданные продукты" (di dalam E19)
E21. BusinessProcess "Оказание юридических услуг" (di dalam E19)
E22. BusinessProcess "Управление строительством жилых и нежилых помещений" (di dalam E19)
E23. BusinessProcess "Обеспечение безопасности объектов недвижимости" (di dalam E19)
E24. BusinessProcess "Поддержка функционирования ИТ инфраструктуры" (di dalam E19)
E25. Container "Информационные системы"
E26. ApplicationComponent "Система управления взаимоотношениями с клиентами" (di dalam E25)
E27. ApplicationComponent "Сайт компании" (di dalam E25)
E28. ApplicationComponent "Система управления персоналом" (di dalam E25)
E29. ApplicationComponent "Система управления финансами (copy)" (di dalam E25)

Hubungan:
R1. Association dari E4 ke E12
R2. Association dari E4 ke E17
R3. Association dari E2 ke E16
R4. Association dari E5 ke E12
R5. Association dari E5 ke E17
R6. Association dari E3 ke E12
R7. Association dari E3 ke E17
R8. Association dari E3 ke E18
R9. Association dari E3 ke E16
R10. Association dari E6 ke E13
R11. Association dari E7 ke E14
R12. Association dari E8 ke E15
R13. Association dari E9 ke E11
R14. Triggering dari E21 ke E12
R15. Triggering dari E21 ke E17
R16. Triggering dari E22 ke E16
R17. Triggering dari E20 ke E12
R18. Triggering dari E20 ke E17
R19. Triggering dari E23 ke E18
R20. Triggering dari E24 ke E15
R21. Triggering dari E24 ke E11
R22. Triggering dari E24 ke E14
R23. Triggering dari E26 ke E11
R24. Triggering dari E26 ke E15
R25. Triggering dari E27 ke E14
R26. Triggering dari E27 ke E15
R27. Triggering dari E28 ke E13
R28. Triggering dari E29 ke E20
R29. Triggering dari E29 ke E21
