Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 53 elements and 64 relationships.
Title: EventStorming

Elements:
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
E12. BusinessRole "Moderator" (inside E11)
E13. BusinessRole "Recommending" (inside E11)
E14. Representation "PendingArtifacts" (inside E11)
E15. Representation "RecentArtifacts" (inside E11)
E16. BusinessRole "AnyMember" (inside E11)
E17. BusinessActor "AnyMember"
E18. BusinessProcess "ReserveEndorsement" (inside E11)
E19. BusinessProcess "EndorseArtifact" (inside E11)
E20. BusinessProcess "CompleteEndorsement" (inside E11)
E21. BusinessActor "Member A"
E22. BusinessEvent "EndorsementReceived" (inside E11)
E23. BusinessEvent "EndorsementCompleted" (inside E11)
E24. BusinessRole "Recommended" (inside E11)
E25. BusinessProcess "ProposeArtifact" (inside E11)
E26. BusinessEvent "ArtifactIsProposed" (inside E11)
E27. BusinessProcess "AcceptArtifact" (inside E11)
E28. BusinessEvent "ArtifactIsAccepted" (inside E11)
E29. BusinessEvent "EndorsementReserved" (inside E11)
E30. OrJunction "Junction" (inside E11)
E31. AndJunction "Junction" (inside E11)
E32. OrJunction "Junction" (inside E11)
E33. OrJunction "Junction" (inside E11)
E34. OrJunction "Junction" (inside E11)
E35. BusinessObject "Competence" (inside E11)
E36. BusinessObject "Artifact" (inside E11)
E37. BusinessObject "Recognizer" (inside E11)
E38. BusinessObject "Specialist" (inside E11)
E39. Label "tenantId: int memberId: int grade: int receivedEndorsements: []Endorsement version: int createdAt: datetime" (inside E11)
E40. Label "tenantId: int id: int name: string createdAt: datetime" (inside E11)
E41. Label "tenantId: int id: int status: []str{'proposed', 'accepted'} name: str description: str url: str competenceIds: []int authorIds: []int createdAt: datetime" (inside E11)
E42. Label "tenantId: int memberId: int grade: int availableEndorsementCount: int pendingEndorsementCount: int version: int createdAt: datetime" (inside E11)
E43. BusinessObject "Endorsement" (inside E11)
E44. BusinessObject "Assignment" (inside E11)
E45. BusinessEvent "GradeAssigned" (inside E11)
E46. BusinessProcess "SyncGrade" (inside E11)
E47. Label "tenantId: int recognizerId: int recognizerGrade: int recognizerVersion: int specialistId: int specialistGrade: int specialistVersion: int artifactId: int createdAt: datetime" (inside E11)
E48. Label "tenantId: int specialistId: int specialistVersion: int assignedGrade: int createdAt: datetime" (inside E11)
E49. BusinessEvent "AvailableEndorsementsExceeded" (inside E11)
E50. BusinessEvent "ArtifactHasAlreadyBeenEndorsedForTheMember" (inside E11)
E51. BusinessProcess "ReleaseEndorsement" (inside E11)
E52. BusinessEvent "EndorsementReleased" (inside E11)
E53. BusinessEvent "HigherGradeCan'tBeEndorsed" (inside E11)

Relationships:
R1. Assignment from E21 to E24
R2. Triggering from E24 to E32
R3. Triggering from E25 to E26
R4. Realization from E25 to E2
R5. Realization from E25 to E5
R6. Flow from E26 to E12
R7. Association from E36 to R3
R8. Association from E14 to R6
R9. Triggering from E12 to E27
R10. Triggering from E12 to E32
R11. Triggering from E27 to E28
R12. Realization from E27 to E7
R13. Flow from E28 to E13
R14. Association from E36 to R11
R15. Triggering from E13 to E32
R16. Triggering from E13 to E18
R17. Association from E15 to R13
R18. Access with accessType=Read from E19 to E37
R19. Triggering from E19 to E30
R20. Triggering from E22 to E20
R21. Triggering from E20 to E23
R22. Association with isDirected=true from E38 to E21
R23. Composition from E38 to E44 "has many"
R24. Composition from E38 to E43 "received_endorsements (has many)"
R25. Association from E38 to R58
R26. Realization from E38 to E6
R27. Realization from E38 to E3
R28. Realization from E38 to E1
R29. Triggering from E33 to E49
R30. Triggering from E33 to E50
R31. Triggering from E33 to E53
R32. Triggering from E33 to E29
R33. Triggering from E49 to E51
R34. Triggering from E50 to E51
R35. Triggering from E53 to E51
R36. Line from E47 to E43
R37. Line from E41 to E36
R38. Realization from E45 to E4
R39. Triggering from E45 to E46
R40. Line from E39 to E38
R41. Line from E48 to E44
R42. Triggering from E32 to E25
R43. Aggregation from E35 to E36
R44. Line from E40 to E35
R45. Association from E37 to R21
R46. Line from E42 to E37
R47. Triggering from E16 to E32
R48. Triggering from E31 to E22
R49. Triggering from E31 to E34
R50. Triggering from E34 to E45
R51. Access with accessType=Write from E46 to E37
R52. Triggering from E18 to E33
R53. Triggering from E29 to E19
R54. Association from E37 to R32
R55. Realization from E37 to E8
R56. Triggering from E51 to E52
R57. Association from E37 to R56
R58. Triggering from E30 to E31
R59. Triggering from E30 to E49
R60. Triggering from E30 to E50
R61. Triggering from E30 to E53
R62. Assignment from E9 to E12
R63. Assignment from E10 to E13
R64. Assignment from E17 to E16
