Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 34 elements and 36 relationships.
Title: Процесс ввода цен

Elements:
E1. BusinessRole "внедренец"
E2. BusinessRole "Ответственный за цены"
E3. BusinessEvent "Распорядение о стоимости обучения"
E4. BusinessProcess "ввод цен в систему"
E5. BusinessProcess "Указание цены для элемента реестра" (inside E4)
E6. BusinessProcess "Указание цены для УП(в)" (inside E4)
E7. BusinessFunction "настройка модуля"
E8. BusinessProcess "Создание цены для элемента реестра" (inside E5)
E9. BusinessProcess "Заполнение вариантов цены для элемента реестра" (inside E5)
E10. BusinessProcess "Публикация цены для элемента реестра" (inside E5)
E11. BusinessProcess "Создание цены для блока УП(в)" (inside E6)
E12. BusinessProcess "Рассчет стоимости блока УП(в)" (inside E6)
E13. BusinessProcess "Заполнение вариантов цены для УП(в)" (inside E6)
E14. BusinessProcess "Публикация цены для блоков УП(в)" (inside E6)
E15. BusinessObject "Утвержденные цены для учебных единиц"
E16. BusinessObject "Цена элемента реестра"
E17. BusinessObject "Цена блока УП(в)"
E18. Representation "Распоряжение о стоимости"
E19. ApplicationService "Ввод цен по УП(в)"
E20. ApplicationComponent "логика работы сеток"
E21. ApplicationService "настройки модуля"
E22. ApplicationService "Ввод цен по элементам реестра"
E23. ApplicationService "Пасчет стоимости блока УП(в)" (inside E19)
E24. DataObject "Элемент реестра"
E25. DataObject "Цена элемента реестра"
E26. DataObject "Блок УП(в)"
E27. DataObject "Цена блока УП(в)"
E28. DataObject "Цена"
E29. DataObject "Вариант цены" (inside E28)
E30. DataObject "Элемент, обладающий ценой"
E31. DataObject "Период действия цены" (inside E28)
E32. DataObject "сетка оплат"
E33. DataObject "категория цены"
E34. DataObject "Элемент цены" (inside E29)

Relationships:
R1. Specialization from E24 to E30
R2. Association from E3 to E15
R3. Triggering from E3 to E4
R4. Serving from E22 to E5
R5. Access with accessType=ReadWrite from E22 to E25
R6. Serving from E19 to E6
R7. Access with accessType=ReadWrite from E19 to E27
R8. Serving from E23 to E12
R9. Access with accessType=ReadWrite from E23 to E25
R10. Composition from E31 to E29
R11. Association from E31 to E30
R12. Association from E29 to E33
R13. Association from E29 to E32
R14. Realization from E18 to E15
R15. Realization from E27 to E17
R16. Specialization from E27 to E28
R17. Association from E27 to E26
R18. Realization from E25 to E16
R19. Specialization from E25 to E28
R20. Association from E25 to E24
R21. Specialization from E26 to E30
R22. Access with accessType=Write from E21 to E33
R23. Serving from E21 to E7
R24. Flow from E7 to E4
R25. Access with accessType=ReadWrite from E20 to E32
R26. Assignment from E2 to E4
R27. Assignment from E1 to E7
R28. Access with accessType=Read from E4 to E15
R29. Access with accessType=ReadWrite from E6 to E17
R30. Flow from E11 to E12
R31. Flow from E13 to E14
R32. Flow from E12 to E13
R33. Access with accessType=ReadWrite from E5 to E16
R34. Flow from E5 to E6
R35. Flow from E9 to E10
R36. Flow from E8 to E9
