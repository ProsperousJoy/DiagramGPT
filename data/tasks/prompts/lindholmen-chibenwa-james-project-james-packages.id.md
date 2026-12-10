Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 14 elemen dan 13 hubungan.
Judul: james-packages

Elemen:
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

Hubungan:
R1. Dependency dari E12 ke E2 "crudq"
R2. Dependency dari E12 ke E11 "crudq"
R3. Dependency dari E12 ke E7 "crudq"
R4. Dependency dari E12 ke E5 "crudq"
R5. Dependency dari E1 ke E12 "store"
R6. Dependency dari E8 ke E9 "smtp"
R7. Dependency dari E9 ke E13 "queue"
R8. Dependency dari E1 ke E13 "dequeue"
R9. Dependency dari E4 ke E14 "test-imap"
R10. Dependency dari E8 ke E14 "imap"
R11. Dependency dari E14 ke E12 "process"
R12. Dependency dari E8 ke E12 "pop3"
R13. Dependency dari E12 ke ?
