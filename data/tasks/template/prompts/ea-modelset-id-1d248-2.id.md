Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 12 hubungan.
Judul: Аккаунтинг

Elemen:
E1. BusinessObject "Задача (Аккаунтинг)"
E2. BusinessObject "Стоимость" (di dalam E1)
E3. BusinessEvent "Задача создана"
E4. BusinessEvent "Назначить цену"
E5. BusinessProcess "Назначение цены"
E6. BusinessObject "Счет"
E7. BusinessObject "Владелец счета" (di dalam E6)
E8. BusinessProcess "Списание стоимости задачи"
E9. BusinessEvent "Списать стоимость задачи"
E10. BusinessEvent "Задача назначена"
E11. BusinessObject "Аудитлог счета" (di dalam E6)
E12. BusinessObject "Баланс счета" (di dalam E6)
E13. BusinessEvent "Задача закрыта"
E14. BusinessEvent "Начислить стоимость задачи"
E15. BusinessProcess "Начисление стоимости задачи"

Hubungan:
R1. Triggering dari E3 ke E4
R2. Access dengan accessType=Write dari E5 ke E2
R3. Triggering dari E4 ke E5
R4. Association dari E12 ke E11
R5. Triggering dari E10 ke E9
R6. Triggering dari E9 ke E8
R7. Access dengan accessType=Read dari E8 ke E2
R8. Access dengan accessType=Write dari E8 ke E11
R9. Triggering dari E13 ke E14
R10. Triggering dari E14 ke E15
R11. Access dengan accessType=Read dari E15 ke E2
R12. Access dengan accessType=Write dari E15 ke E11
