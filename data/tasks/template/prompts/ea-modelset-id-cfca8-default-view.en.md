Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 30 relationships.
Title: Default View

Elements:
E1. BusinessActor "Клиент, который заказывает доставку"
E2. Contract "Чек"
E3. Contract "Договор об оказании услуг"
E4. BusinessProcess "Доставка отправления от клиента в офис компании"
E5. BusinessProcess "Подписать договор" (inside E4)
E6. BusinessProcess "Получить оплату" (inside E4)
E7. BusinessProcess "Доставить груз и договор в офис" (inside E4)
E8. BusinessRole "Запрос на доставку в офис обработан"
E9. BusinessProcess "Доставить чек в бухгалтерию" (inside E4)
E10. BusinessProcess "Связаться с клиентом" (inside E4)
E11. BusinessProcess "Проконсультировать клиента и учесть его требования" (inside E4)
E12. BusinessProcess "Устно подтвердить условия доставки по договору" (inside E4)
E13. BusinessProcess "Определить оптимальные маршруты (туда и обратно)" (inside E4)
E14. BusinessRole "Получен запрос на доставку в офис компании"
E15. BusinessProcess "Приехать по адресу" (inside E4)
E16. AndJunction "Junction" (inside E4)
E17. BusinessProcess "Отказаться от договора" (inside E4)
E18. BusinessActor "Специалист по приему отправлений"
E19. BusinessActor "Бухгалтерия"
E20. BusinessActor "Секретарь"
E21. BusinessActor "Планировщик маршрутов"
E22. BusinessActor "Курьер"

Relationships:
R1. Association from E10 to E11
R2. Association from E11 to E12
R3. Association from E12 to E20
R4. Association from E12 to E13
R5. Association from E15 to E16
R6. Association from E5 to E6
R7. Association from E5 to E16
R8. Association from E13 to E21
R9. Association from E13 to E15
R10. Association from E17 to E16
R11. Association from E6 to E7
R12. Association from E7 to E9
R13. Association from E9 to E19
R14. Association from E9 to E8
R15. Association from E1 to E10
R16. Association from E1 to E11
R17. Association from E1 to E5
R18. Association from E1 to E17
R19. Association from E14 to E10
R20. Association from E20 to E10
R21. Association from E20 to E11
R22. Association from E22 to E15
R23. Association from E22 to E6
R24. Association from E22 to E7
R25. Association from E22 to E9
R26. Association from E18 to E7
R27. Association from E2 to E6
R28. Association from E2 to E9
R29. Association from E3 to E5
R30. Association from E3 to E7
