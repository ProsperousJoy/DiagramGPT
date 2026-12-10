Draw the following UML diagram in UML XMI. It has 14 elements and 13 relationships.
Title: james-packages

Elements:
E1. Package "org.apache.james:spool"
E2. Package "org.apache.james:mailbox"
E3. Package "org.apache.james:container"
E4. Package "org.apache.james:test"
E5. Package "org.apache.james:user"
E6. Package "org.apache.james:util"
E7. Package "org.apache.james:domainlist"
E8. Package "org.apache.james:server"
E9. Package "org.apache.james:protocols"
E10. Package "org.apache.james:dnsservice"
E11. Package "org.apache.james:mail"
E12. Package "org.apache.james:store"
E13. Package "org.apache.james:core"
E14. Package "org.apache.james:imap"

Relationships:
R1. Dependency from E12 to E2 "crudq"
R2. Dependency from E12 to E11 "crudq"
R3. Dependency from E12 to E7 "crudq"
R4. Dependency from E12 to E5 "crudq"
R5. Dependency from E1 to E12 "store"
R6. Dependency from E8 to E9 "smtp"
R7. Dependency from E9 to E13 "queue"
R8. Dependency from E1 to E13 "dequeue"
R9. Dependency from E4 to E14 "test-imap"
R10. Dependency from E8 to E14 "imap"
R11. Dependency from E14 to E12 "process"
R12. Dependency from E8 to E12 "pop3"
R13. Dependency from E12 to ?
