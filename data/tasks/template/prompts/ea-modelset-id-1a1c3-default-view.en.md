Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 5 relationships.
Title: Default View

Elements:
E1. BusinessActor "ООО Пальма"
E2. BusinessActor "Генеральный директор" (inside E1)
E3. BusinessActor "Коммерческий директор" (inside E1)
E4. BusinessActor "Директор по общим вопросам" (inside E1)
E5. BusinessRole "Коммерческая деятельность" (inside E1)
E6. BusinessActor "Офис продаж" (inside E3)
E7. BusinessActor "Менеджеры (4 чел)" (inside E6)
E8. BusinessActor "Секретари (2 чел)" (inside E6)
E9. BusinessRole "ИТ Поддержка" (inside E1)
E10. BusinessActor "ИТ Специалист" (inside E3)
E11. BusinessRole "Выполнение плана продаж" (inside E1)
E12. BusinessActor "Маркетолог" (inside E3)

Relationships:
R1. Association from E3 to E5
R2. Association from E10 to E9
R3. Association from E12 to E11
R4. Association from E2 to E3
R5. Association from E2 to E4
