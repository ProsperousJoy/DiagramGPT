Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 34 elemen dan 36 hubungan.
Judul: Процесс ввода цен

Elemen:
E1. BusinessRole "внедренец"
E2. BusinessRole "Ответственный за цены"
E3. BusinessEvent "Распорядение о стоимости обучения"
E4. BusinessProcess "ввод цен в систему"
E5. BusinessProcess "Указание цены для элемента реестра" (di dalam E4)
E6. BusinessProcess "Указание цены для УП(в)" (di dalam E4)
E7. BusinessFunction "настройка модуля"
E8. BusinessProcess "Создание цены для элемента реестра" (di dalam E5)
E9. BusinessProcess "Заполнение вариантов цены для элемента реестра" (di dalam E5)
E10. BusinessProcess "Публикация цены для элемента реестра" (di dalam E5)
E11. BusinessProcess "Создание цены для блока УП(в)" (di dalam E6)
E12. BusinessProcess "Рассчет стоимости блока УП(в)" (di dalam E6)
E13. BusinessProcess "Заполнение вариантов цены для УП(в)" (di dalam E6)
E14. BusinessProcess "Публикация цены для блоков УП(в)" (di dalam E6)
E15. BusinessObject "Утвержденные цены для учебных единиц"
E16. BusinessObject "Цена элемента реестра"
E17. BusinessObject "Цена блока УП(в)"
E18. Representation "Распоряжение о стоимости"
E19. ApplicationService "Ввод цен по УП(в)"
E20. ApplicationComponent "логика работы сеток"
E21. ApplicationService "настройки модуля"
E22. ApplicationService "Ввод цен по элементам реестра"
E23. ApplicationService "Пасчет стоимости блока УП(в)" (di dalam E19)
E24. DataObject "Элемент реестра"
E25. DataObject "Цена элемента реестра"
E26. DataObject "Блок УП(в)"
E27. DataObject "Цена блока УП(в)"
E28. DataObject "Цена"
E29. DataObject "Вариант цены" (di dalam E28)
E30. DataObject "Элемент, обладающий ценой"
E31. DataObject "Период действия цены" (di dalam E28)
E32. DataObject "сетка оплат"
E33. DataObject "категория цены"
E34. DataObject "Элемент цены" (di dalam E29)

Hubungan:
R1. Specialization dari E24 ke E30
R2. Association dari E3 ke E15
R3. Triggering dari E3 ke E4
R4. Serving dari E22 ke E5
R5. Access dengan accessType=ReadWrite dari E22 ke E25
R6. Serving dari E19 ke E6
R7. Access dengan accessType=ReadWrite dari E19 ke E27
R8. Serving dari E23 ke E12
R9. Access dengan accessType=ReadWrite dari E23 ke E25
R10. Composition dari E31 ke E29
R11. Association dari E31 ke E30
R12. Association dari E29 ke E33
R13. Association dari E29 ke E32
R14. Realization dari E18 ke E15
R15. Realization dari E27 ke E17
R16. Specialization dari E27 ke E28
R17. Association dari E27 ke E26
R18. Realization dari E25 ke E16
R19. Specialization dari E25 ke E28
R20. Association dari E25 ke E24
R21. Specialization dari E26 ke E30
R22. Access dengan accessType=Write dari E21 ke E33
R23. Serving dari E21 ke E7
R24. Flow dari E7 ke E4
R25. Access dengan accessType=ReadWrite dari E20 ke E32
R26. Assignment dari E2 ke E4
R27. Assignment dari E1 ke E7
R28. Access dengan accessType=Read dari E4 ke E15
R29. Access dengan accessType=ReadWrite dari E6 ke E17
R30. Flow dari E11 ke E12
R31. Flow dari E13 ke E14
R32. Flow dari E12 ke E13
R33. Access dengan accessType=ReadWrite dari E5 ke E16
R34. Flow dari E5 ke E6
R35. Flow dari E9 ke E10
R36. Flow dari E8 ke E9
