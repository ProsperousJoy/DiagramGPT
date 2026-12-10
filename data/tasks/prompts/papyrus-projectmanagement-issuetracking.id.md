Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 29 elemen dan 9 hubungan.
Judul: IssueTracking

Elemen:
E1. Class "WorkItem"
E2. Class "Attachment"
E3. Class "Comment"
E4. Class "Issue"
E5. Class "User"
E6. Enumeration "Severity"
E7. EnumerationLiteral "trivial" (di dalam E6)
E8. EnumerationLiteral "minor" (di dalam E6)
E9. EnumerationLiteral "normal" (di dalam E6)
E10. EnumerationLiteral "major" (di dalam E6)
E11. EnumerationLiteral "criticial" (di dalam E6)
E12. EnumerationLiteral "blocker" (di dalam E6)
E13. Enumeration "Status"
E14. EnumerationLiteral "unconfirmed" (di dalam E13)
E15. EnumerationLiteral "new" (di dalam E13)
E16. EnumerationLiteral "assigned" (di dalam E13)
E17. EnumerationLiteral "resolved" (di dalam E13)
E18. EnumerationLiteral "closed" (di dalam E13)
E19. Enumeration "Solution"
E20. EnumerationLiteral "worksForMe" (di dalam E19)
E21. EnumerationLiteral "duplicate" (di dalam E19)
E22. EnumerationLiteral "invalid" (di dalam E19)
E23. EnumerationLiteral "wontFix" (di dalam E19)
E24. EnumerationLiteral "fixed" (di dalam E19)
E25. Enumeration "IssueRelationshipType"
E26. EnumerationLiteral "duplicate" (di dalam E25)
E27. EnumerationLiteral "blockedBy" (di dalam E25)
E28. EnumerationLiteral "seeAlso" (di dalam E25)
E29. Constraint "solution" (di dalam E4)

Hubungan:
R1. Generalization dari E4 ke E1
R2. AssociationClass dari E4 ke E4 "IssueRelationship"
R3. Association dengan aggregation=composite dari E3 ke E4
R4. Association dari E5 ke E4 "author"
R5. Association dari E5 ke E3
R6. Association dari E5 ke E4
R7. Association dari E3 ke E3 "response"
R8. Association dengan aggregation=shared dari E2 ke E4
R9. Association dari E5 ke E2
