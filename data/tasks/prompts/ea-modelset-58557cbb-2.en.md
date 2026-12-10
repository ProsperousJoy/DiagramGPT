Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 22 relationships.
Title: Структура модуля

Elements:
E1. ApplicationService "Ввод цен по УП(в)"
E2. ApplicationComponent "логика работы сеток"
E3. ApplicationService "настройки модуля"
E4. ApplicationService "Ввод цен по элементам реестра"
E5. ApplicationService "Пасчет стоимости блока УП(в)" (inside E1)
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
E17. DataObject "Вариант цены" (inside E16)
E18. DataObject "Период действия цены" (inside E16)
E19. DataObject "Элемент, обладающий ценой"
E20. DataObject "сетка оплат"
E21. DataObject "категория цены"
E22. DataObject "Элемент цены" (inside E17)

Relationships:
R1. Association from E18 to E19
R2. Composition from E18 to E17
R3. Association from E17 to E20
R4. Association from E17 to E21
R5. Access with accessType=ReadWrite from E2 to E20
R6. Access with accessType=Read from E10 to E18
R7. Aggregation from E10 to E11
R8. Aggregation from E6 to E10
R9. Serving from E6 to E4
R10. Serving from E8 to E1
R11. Composition from E8 to E9
R12. Aggregation from E8 to E7
R13. Aggregation from E7 to E10
R14. Access with accessType=ReadWrite from E13 to E18
R15. Access with accessType=ReadWrite from E14 to E17
R16. Access with accessType=Read from E15 to E17
R17. Serving from E9 to E5
R18. Composition from E11 to E13
R19. Composition from E11 to E14
R20. Composition from E11 to E15
R21. Serving from E12 to E3
R22. Access with accessType=Write from E12 to E21
