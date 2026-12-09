Draw the following UML diagram in UML XMI. It has 29 elements and 9 relationships.
Title: IssueTracking

Elements:
E1. Class "WorkItem"
E2. Class "Attachment"
E3. Class "Comment"
E4. Class "Issue"
E5. Class "User"
E6. Enumeration "Severity"
E7. EnumerationLiteral "trivial" (inside E6)
E8. EnumerationLiteral "minor" (inside E6)
E9. EnumerationLiteral "normal" (inside E6)
E10. EnumerationLiteral "major" (inside E6)
E11. EnumerationLiteral "criticial" (inside E6)
E12. EnumerationLiteral "blocker" (inside E6)
E13. Enumeration "Status"
E14. EnumerationLiteral "unconfirmed" (inside E13)
E15. EnumerationLiteral "new" (inside E13)
E16. EnumerationLiteral "assigned" (inside E13)
E17. EnumerationLiteral "resolved" (inside E13)
E18. EnumerationLiteral "closed" (inside E13)
E19. Enumeration "Solution"
E20. EnumerationLiteral "worksForMe" (inside E19)
E21. EnumerationLiteral "duplicate" (inside E19)
E22. EnumerationLiteral "invalid" (inside E19)
E23. EnumerationLiteral "wontFix" (inside E19)
E24. EnumerationLiteral "fixed" (inside E19)
E25. Enumeration "IssueRelationshipType"
E26. EnumerationLiteral "duplicate" (inside E25)
E27. EnumerationLiteral "blockedBy" (inside E25)
E28. EnumerationLiteral "seeAlso" (inside E25)
E29. Constraint "solution" (inside E4)

Relationships:
R1. Generalization from E4 to E1
R2. AssociationClass from E4 to E4 "IssueRelationship"
R3. Association with aggregation=composite from E3 to E4
R4. Association from E5 to E4 "author"
R5. Association from E5 to E3
R6. Association from E5 to E4
R7. Association from E3 to E3 "response"
R8. Association with aggregation=shared from E2 to E4
R9. Association from E5 to E2
