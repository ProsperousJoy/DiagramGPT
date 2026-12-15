Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 5 hubungan.
Judul: Default View

Elemen:
E1. BusinessActor "ООО Пальма"
E2. BusinessActor "Генеральный директор" (di dalam E1)
E3. BusinessActor "Коммерческий директор" (di dalam E1)
E4. BusinessActor "Директор по общим вопросам" (di dalam E1)
E5. BusinessRole "Коммерческая деятельность" (di dalam E1)
E6. BusinessActor "Офис продаж" (di dalam E3)
E7. BusinessActor "Менеджеры (4 чел)" (di dalam E6)
E8. BusinessActor "Секретари (2 чел)" (di dalam E6)
E9. BusinessRole "ИТ Поддержка" (di dalam E1)
E10. BusinessActor "ИТ Специалист" (di dalam E3)
E11. BusinessRole "Выполнение плана продаж" (di dalam E1)
E12. BusinessActor "Маркетолог" (di dalam E3)

Hubungan:
R1. Association dari E3 ke E5
R2. Association dari E10 ke E9
R3. Association dari E12 ke E11
R4. Association dari E2 ke E3
R5. Association dari E2 ke E4
