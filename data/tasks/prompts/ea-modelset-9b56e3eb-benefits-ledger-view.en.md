Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 30 elements and 33 relationships.
Title: Benefits Ledger View

Elements:
E1. DataObject "asset_account"
E2. DataObject "liability_account"
E3. DataObject "owners_equity_account"
E4. DataObject "account"
E5. DataObject "transaction_detail (journal entry)"
E6. DataObject "revenue_account"
E7. DataObject "expense_account"
E8. DataObject "general_ledger_account"
E9. DataObject "general_ledger_account_balance"
E10. DataObject "general_ledger_account"
E11. DataObject "internal_organization"
E12. DataObject "transaction"
E13. DataObject "responsible_party"
E14. DataObject "month_of_year_timespan"
E15. DataObject "premium_billing_transaction"
E16. DataObject "quarter_of_year_timespan"
E17. DataObject "timespan"
E18. DataObject "premium_variance_transaction"
E19. DataObject "obligation_transaction"
E20. DataObject "aptc_credit_transaction"
E21. DataObject "fiscal_year_timespan"
E22. DataObject "credit_memo_transaction"
E23. DataObject "payment_transaction"
E24. DataObject "calendar_year_timespan"
E25. Container "Business Transactions"
E26. DataObject "aptc_credit" (inside E25)
E27. DataObject "premium_payment" (inside E25)
E28. DataObject "invoice" (inside E25)
E29. DataObject "receipt"
E30. DataObject "disbursement"

Relationships:
R1. Composition from E27 to E29
R2. Composition from E27 to E30
R3. Composition from E17 to E17 "within"
R4. Composition from E17 to E11
R5. Composition from E17 to E9
R6. Specialization from E1 to E4
R7. Composition from E8 to E4
R8. Composition from E8 to E11
R9. Composition from E8 to E9
R10. Composition from E8 to E5
R11. Specialization from E24 to E17
R12. Specialization from E2 to E4
R13. Specialization from E3 to E4
R14. Specialization from E6 to E4
R15. Specialization from E7 to E4
R16. Specialization from E21 to E17
R17. Specialization from E16 to E17
R18. Specialization from E14 to E17
R19. Composition from E19 to E28 "originated_from"
R20. Specialization from E19 to E12
R21. Composition from E23 to E27 "posted_via"
R22. Specialization from E23 to E12
R23. Specialization from E22 to E19
R24. Specialization from E20 to E19
R25. Specialization from E15 to E19
R26. Composition from E18 to E26 "originated_from"
R27. Specialization from E18 to E12
R28. Composition from E12 to E11
R29. Composition from E12 to E13
R30. Aggregation from E12 to E5
R31. Composition from E5 to E5
R32. Composition from E9 to E5
R33. Specialization from E10 to E4
