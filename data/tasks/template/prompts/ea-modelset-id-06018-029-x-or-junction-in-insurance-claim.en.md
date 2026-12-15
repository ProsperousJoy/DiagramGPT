Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 4 relationships.
Title: 029 (X)OR Junction in insurance claim

Elements:
E1. BusinessProcess "Pay Claim"
E2. BusinessProcess "Judge Claim"
E3. BusinessProcess "Deny Claim"
E4. OrJunction "Junction"
E5. BusinessProcess "Visit Claimant"

Relationships:
R1. Triggering from E2 to E4
R2. Triggering from E4 to E1 "Accepted"
R3. Triggering from E4 to E3 "Rejected"
R4. Triggering from E4 to E5 "Doubted"
