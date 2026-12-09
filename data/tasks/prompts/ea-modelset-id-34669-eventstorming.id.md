Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 53 elemen dan 64 hubungan.
Judul: EventStorming

Elemen:
E1. Requirement "Допускается одна рекомендация рекомендующего за один конкретный артефакт рекомендуемого."
E2. Requirement "Основанием для каждой рекомендации должен служить факт конкретного вклада участника в достижение целей Организации."
E3. Requirement "Рекомендации от участников более низкого квалификационного класса не допускаются."
E4. Requirement "Требуемые количества рекомендаций по квалификационным классам: эксперт - 20 рекомендаций Экспертов; кандидат в эксперты - 10 рекомендаций Кандидатов в эксперты; 1 класс - 7 рекомендаций 1-го класса; 2 класс - 5 рекомендаций 2-го класса; 3 класс - 3 рекомендации 3-го класса; без класса - по умолчанию."
E5. Requirement "рекомендуемая трудоемкость одного артефакта на каждого его исполнителя должна составлять от 20 до 80 часов; маленькие артефакты рекомендуется группировать, большие - декомпозировать;"
E6. Requirement "Одна рекомендация от участника претендуемого (или более высокого) квалификационного класса равноценна двум рекомендациям от участников текущего квалификационного класса."
E7. Requirement "предлагаемые артефакты могут проходить процедуру одобрения Комитетом Организации по его усмотрению."
E8. Requirement "Каждый участник может отдать 20 рекомендаций (признаний) в год в пользу других участников."
E9. BusinessActor "Committee"
E10. BusinessActor "Member B"
E11. Grouping "Grade BC"
E12. BusinessRole "Moderator" (di dalam E11)
E13. BusinessRole "Recommending" (di dalam E11)
E14. Representation "PendingArtifacts" (di dalam E11)
E15. Representation "RecentArtifacts" (di dalam E11)
E16. BusinessRole "AnyMember" (di dalam E11)
E17. BusinessActor "AnyMember"
E18. BusinessProcess "ReserveEndorsement" (di dalam E11)
E19. BusinessProcess "EndorseArtifact" (di dalam E11)
E20. BusinessProcess "CompleteEndorsement" (di dalam E11)
E21. BusinessActor "Member A"
E22. BusinessEvent "EndorsementReceived" (di dalam E11)
E23. BusinessEvent "EndorsementCompleted" (di dalam E11)
E24. BusinessRole "Recommended" (di dalam E11)
E25. BusinessProcess "ProposeArtifact" (di dalam E11)
E26. BusinessEvent "ArtifactIsProposed" (di dalam E11)
E27. BusinessProcess "AcceptArtifact" (di dalam E11)
E28. BusinessEvent "ArtifactIsAccepted" (di dalam E11)
E29. BusinessEvent "EndorsementReserved" (di dalam E11)
E30. OrJunction "Junction" (di dalam E11)
E31. AndJunction "Junction" (di dalam E11)
E32. OrJunction "Junction" (di dalam E11)
E33. OrJunction "Junction" (di dalam E11)
E34. OrJunction "Junction" (di dalam E11)
E35. BusinessObject "Competence" (di dalam E11)
E36. BusinessObject "Artifact" (di dalam E11)
E37. BusinessObject "Recognizer" (di dalam E11)
E38. BusinessObject "Specialist" (di dalam E11)
E39. Label "tenantId: int memberId: int grade: int receivedEndorsements: []Endorsement version: int createdAt: datetime" (di dalam E11)
E40. Label "tenantId: int id: int name: string createdAt: datetime" (di dalam E11)
E41. Label "tenantId: int id: int status: []str{'proposed', 'accepted'} name: str description: str url: str competenceIds: []int authorIds: []int createdAt: datetime" (di dalam E11)
E42. Label "tenantId: int memberId: int grade: int availableEndorsementCount: int pendingEndorsementCount: int version: int createdAt: datetime" (di dalam E11)
E43. BusinessObject "Endorsement" (di dalam E11)
E44. BusinessObject "Assignment" (di dalam E11)
E45. BusinessEvent "GradeAssigned" (di dalam E11)
E46. BusinessProcess "SyncGrade" (di dalam E11)
E47. Label "tenantId: int recognizerId: int recognizerGrade: int recognizerVersion: int specialistId: int specialistGrade: int specialistVersion: int artifactId: int createdAt: datetime" (di dalam E11)
E48. Label "tenantId: int specialistId: int specialistVersion: int assignedGrade: int createdAt: datetime" (di dalam E11)
E49. BusinessEvent "AvailableEndorsementsExceeded" (di dalam E11)
E50. BusinessEvent "ArtifactHasAlreadyBeenEndorsedForTheMember" (di dalam E11)
E51. BusinessProcess "ReleaseEndorsement" (di dalam E11)
E52. BusinessEvent "EndorsementReleased" (di dalam E11)
E53. BusinessEvent "HigherGradeCan'tBeEndorsed" (di dalam E11)

Hubungan:
R1. Assignment dari E21 ke E24
R2. Triggering dari E24 ke E32
R3. Triggering dari E25 ke E26
R4. Realization dari E25 ke E2
R5. Realization dari E25 ke E5
R6. Flow dari E26 ke E12
R7. Association dari E36 ke R3
R8. Association dari E14 ke R6
R9. Triggering dari E12 ke E27
R10. Triggering dari E12 ke E32
R11. Triggering dari E27 ke E28
R12. Realization dari E27 ke E7
R13. Flow dari E28 ke E13
R14. Association dari E36 ke R11
R15. Triggering dari E13 ke E32
R16. Triggering dari E13 ke E18
R17. Association dari E15 ke R13
R18. Access dengan accessType=Read dari E19 ke E37
R19. Triggering dari E19 ke E30
R20. Triggering dari E22 ke E20
R21. Triggering dari E20 ke E23
R22. Association dengan isDirected=true dari E38 ke E21
R23. Composition dari E38 ke E44 "has many"
R24. Composition dari E38 ke E43 "received_endorsements (has many)"
R25. Association dari E38 ke R58
R26. Realization dari E38 ke E6
R27. Realization dari E38 ke E3
R28. Realization dari E38 ke E1
R29. Triggering dari E33 ke E49
R30. Triggering dari E33 ke E50
R31. Triggering dari E33 ke E53
R32. Triggering dari E33 ke E29
R33. Triggering dari E49 ke E51
R34. Triggering dari E50 ke E51
R35. Triggering dari E53 ke E51
R36. Line dari E47 ke E43
R37. Line dari E41 ke E36
R38. Realization dari E45 ke E4
R39. Triggering dari E45 ke E46
R40. Line dari E39 ke E38
R41. Line dari E48 ke E44
R42. Triggering dari E32 ke E25
R43. Aggregation dari E35 ke E36
R44. Line dari E40 ke E35
R45. Association dari E37 ke R21
R46. Line dari E42 ke E37
R47. Triggering dari E16 ke E32
R48. Triggering dari E31 ke E22
R49. Triggering dari E31 ke E34
R50. Triggering dari E34 ke E45
R51. Access dengan accessType=Write dari E46 ke E37
R52. Triggering dari E18 ke E33
R53. Triggering dari E29 ke E19
R54. Association dari E37 ke R32
R55. Realization dari E37 ke E8
R56. Triggering dari E51 ke E52
R57. Association dari E37 ke R56
R58. Triggering dari E30 ke E31
R59. Triggering dari E30 ke E49
R60. Triggering dari E30 ke E50
R61. Triggering dari E30 ke E53
R62. Assignment dari E9 ke E12
R63. Assignment dari E10 ke E13
R64. Assignment dari E17 ke E16
