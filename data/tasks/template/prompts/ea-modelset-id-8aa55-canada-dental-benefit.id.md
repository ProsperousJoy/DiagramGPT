Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 31 elemen dan 6 hubungan.
Judul: Canada Dental Benefit

Elemen:
E1. Value "A Long-Term Dental Care Program in Canada (Value)"
E2. Label "Canada Dental Benefit"
E3. Label "All content here is from documents "https://www.canada.ca/en/revenue-agency/services/child-family-benefits/dental-benefit.html" AND "https://www.canada.ca/en/department-finance/news/2022/09/making-dental-care-more-affordable-the-canada-dental-benefit.html""
E4. Label "DRAFT"
E5. Label "Bill C-31: An Act respecting cost of living relief measures related to dental care and rental housing."
E6. Label "EA Review: 2022-11-23"
E7. CourseOfAction "Tax-Free Payment $260 (Course of Action)"
E8. Meaning "Available For Each Eligible Child (Meaning)"
E9. Assessment "Estimated $938M for 500K Canadian children (Assessment)"
E10. Goal "Help Lower Dental Costs for Eligible Families (Goal)"
E11. Assessment "Adjusted Family Net Income (Assessment)"
E12. CourseOfAction "Tax-Free Payment $390 (Course of Action)"
E13. Meaning "Available Only For Two Periods (Meaning)"
E14. AndJunction "Junction"
E15. Constraint "No Access to Private Dental Care Coverage (Constraint)"
E16. CourseOfAction "Tax-Free Payment $650 (Course of Action)"
E17. Meaning "Maximum of Two Payments Per Child (Meaning)"
E18. BusinessProcess "File Your Income Taxes (Business Process)"
E19. Constraint "Having Out of Pocket Dental Care Expenses (Constraint)"
E20. BusinessCollaboration "Application Platform Collaboration"
E21. BusinessProcess "Confirm Receipt Of Canada Child Benefit (Business Process)"
E22. Constraint "Need To Provide Documentation, Verify Out of Pocket Expenses (Constraint)"
E23. BusinessRole "Health Canada (Business Role)" (di dalam E20)
E24. Plateau "Part 1 of Bill C-31 (Plateau)"
E25. ImplementationEvent "Enactment of Dental Benefit and Rental Housing Benefit Acts (Implementation Event)"
E26. BusinessProcess "Confirm you have access to your CRA My Account (Business Process)"
E27. BusinessRole "Canada Revenue Agency (Business Role)" (di dalam E20)
E28. BusinessProcess "Set Up Direct Deposit (Business Process)"
E29. Plateau "Part 2 of Bill C-31 (Plateau)"
E30. ImplementationEvent "Period Two Applications Open 2023-07-01 (Implementation Event)"
E31. BusinessProcess "Estimate How Much You Could Get (Business Process)"

Hubungan:
R1. Flow dari E25 ke E24
R2. Flow dari E24 ke E30
R3. Flow dari E30 ke E29
R4. Triggering dari E14 ke E7 "$80K < $90K"
R5. Triggering dari E14 ke E12 "$70K <$80K"
R6. Triggering dari E14 ke E16 "<$70K"
