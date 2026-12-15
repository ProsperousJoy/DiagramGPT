Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 9 relationships.
Title: External Depedency

Elements:
E1. ApplicationFunction "Register New Subscription"
E2. ApplicationComponent "Frontend"
E3. ApplicationComponent "Account Service"
E4. ApplicationFunction "Renew Credits"
E5. ApplicationService "Subscription Management"
E6. Node "Paypal Infrastructure"
E7. Node "SaaS Tool Infrastructure"
E8. Node "Frontend Node" (inside E7)
E9. Node "Account Node" (inside E7)
E10. CommunicationNetwork "Internet"

Relationships:
R1. Realization from E8 to E2
R2. Realization from E9 to E3
R3. Assignment from E2 to E1
R4. Assignment from E3 to E4
R5. Serving from E5 to E1
R6. Serving from E5 to E4
R7. Realization from E6 to E5
R8. Association from E10 to E7
R9. Association from E10 to E6
