Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 30 hubungan.
Judul: Default View

Elemen:
E1. BusinessActor "Клиент, который заказывает доставку"
E2. Contract "Чек"
E3. Contract "Договор об оказании услуг"
E4. BusinessProcess "Доставка отправления от клиента в офис компании"
E5. BusinessProcess "Подписать договор" (di dalam E4)
E6. BusinessProcess "Получить оплату" (di dalam E4)
E7. BusinessProcess "Доставить груз и договор в офис" (di dalam E4)
E8. BusinessRole "Запрос на доставку в офис обработан"
E9. BusinessProcess "Доставить чек в бухгалтерию" (di dalam E4)
E10. BusinessProcess "Связаться с клиентом" (di dalam E4)
E11. BusinessProcess "Проконсультировать клиента и учесть его требования" (di dalam E4)
E12. BusinessProcess "Устно подтвердить условия доставки по договору" (di dalam E4)
E13. BusinessProcess "Определить оптимальные маршруты (туда и обратно)" (di dalam E4)
E14. BusinessRole "Получен запрос на доставку в офис компании"
E15. BusinessProcess "Приехать по адресу" (di dalam E4)
E16. AndJunction "Junction" (di dalam E4)
E17. BusinessProcess "Отказаться от договора" (di dalam E4)
E18. BusinessActor "Специалист по приему отправлений"
E19. BusinessActor "Бухгалтерия"
E20. BusinessActor "Секретарь"
E21. BusinessActor "Планировщик маршрутов"
E22. BusinessActor "Курьер"

Hubungan:
R1. Association dari E10 ke E11
R2. Association dari E11 ke E12
R3. Association dari E12 ke E20
R4. Association dari E12 ke E13
R5. Association dari E15 ke E16
R6. Association dari E5 ke E6
R7. Association dari E5 ke E16
R8. Association dari E13 ke E21
R9. Association dari E13 ke E15
R10. Association dari E17 ke E16
R11. Association dari E6 ke E7
R12. Association dari E7 ke E9
R13. Association dari E9 ke E19
R14. Association dari E9 ke E8
R15. Association dari E1 ke E10
R16. Association dari E1 ke E11
R17. Association dari E1 ke E5
R18. Association dari E1 ke E17
R19. Association dari E14 ke E10
R20. Association dari E20 ke E10
R21. Association dari E20 ke E11
R22. Association dari E22 ke E15
R23. Association dari E22 ke E6
R24. Association dari E22 ke E7
R25. Association dari E22 ke E9
R26. Association dari E18 ke E7
R27. Association dari E2 ke E6
R28. Association dari E2 ke E9
R29. Association dari E3 ke E5
R30. Association dari E3 ke E7
