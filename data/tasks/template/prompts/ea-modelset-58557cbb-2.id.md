Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 22 hubungan.
Judul: Структура модуля

Elemen:
E1. ApplicationService "Ввод цен по УП(в)"
E2. ApplicationComponent "логика работы сеток"
E3. ApplicationService "настройки модуля"
E4. ApplicationService "Ввод цен по элементам реестра"
E5. ApplicationService "Пасчет стоимости блока УП(в)" (di dalam E1)
E6. ApplicationInterface "Вкладка «Цена» на элементе реестра"
E7. ApplicationInterface "Список цен на блок УП(в)"
E8. ApplicationInterface "Список учебных единиц на вкладке «Цена» на УП(в)"
E9. ApplicationInterface "Кнопка «рассчитать» для блока УП(в)"
E10. ApplicationInterface "Список цен элемена, обладающего ценой"
E11. ApplicationInterface "CRUD цены"
E12. ApplicationInterface "Справочник категорий цен"
E13. ApplicationInterface "Форма доб./ред. периода действия цены"
E14. ApplicationInterface "Форма доб./ред. варианта цены"
E15. ApplicationInterface "Карточка варианта цены"
E16. DataObject "Цена"
E17. DataObject "Вариант цены" (di dalam E16)
E18. DataObject "Период действия цены" (di dalam E16)
E19. DataObject "Элемент, обладающий ценой"
E20. DataObject "сетка оплат"
E21. DataObject "категория цены"
E22. DataObject "Элемент цены" (di dalam E17)

Hubungan:
R1. Association dari E18 ke E19
R2. Composition dari E18 ke E17
R3. Association dari E17 ke E20
R4. Association dari E17 ke E21
R5. Access dengan accessType=ReadWrite dari E2 ke E20
R6. Access dengan accessType=Read dari E10 ke E18
R7. Aggregation dari E10 ke E11
R8. Aggregation dari E6 ke E10
R9. Serving dari E6 ke E4
R10. Serving dari E8 ke E1
R11. Composition dari E8 ke E9
R12. Aggregation dari E8 ke E7
R13. Aggregation dari E7 ke E10
R14. Access dengan accessType=ReadWrite dari E13 ke E18
R15. Access dengan accessType=ReadWrite dari E14 ke E17
R16. Access dengan accessType=Read dari E15 ke E17
R17. Serving dari E9 ke E5
R18. Composition dari E11 ke E13
R19. Composition dari E11 ke E14
R20. Composition dari E11 ke E15
R21. Serving dari E12 ke E3
R22. Access dengan accessType=Write dari E12 ke E21
