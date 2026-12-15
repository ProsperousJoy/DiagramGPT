Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 30 elemen dan 33 hubungan.
Judul: Benefits Ledger View

Elemen:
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
E26. DataObject "aptc_credit" (di dalam E25)
E27. DataObject "premium_payment" (di dalam E25)
E28. DataObject "invoice" (di dalam E25)
E29. DataObject "receipt"
E30. DataObject "disbursement"

Hubungan:
R1. Composition dari E27 ke E29
R2. Composition dari E27 ke E30
R3. Composition dari E17 ke E17 "within"
R4. Composition dari E17 ke E11
R5. Composition dari E17 ke E9
R6. Specialization dari E1 ke E4
R7. Composition dari E8 ke E4
R8. Composition dari E8 ke E11
R9. Composition dari E8 ke E9
R10. Composition dari E8 ke E5
R11. Specialization dari E24 ke E17
R12. Specialization dari E2 ke E4
R13. Specialization dari E3 ke E4
R14. Specialization dari E6 ke E4
R15. Specialization dari E7 ke E4
R16. Specialization dari E21 ke E17
R17. Specialization dari E16 ke E17
R18. Specialization dari E14 ke E17
R19. Composition dari E19 ke E28 "originated_from"
R20. Specialization dari E19 ke E12
R21. Composition dari E23 ke E27 "posted_via"
R22. Specialization dari E23 ke E12
R23. Specialization dari E22 ke E19
R24. Specialization dari E20 ke E19
R25. Specialization dari E15 ke E19
R26. Composition dari E18 ke E26 "originated_from"
R27. Specialization dari E18 ke E12
R28. Composition dari E12 ke E11
R29. Composition dari E12 ke E13
R30. Aggregation dari E12 ke E5
R31. Composition dari E5 ke E5
R32. Composition dari E9 ke E5
R33. Specialization dari E10 ke E4
