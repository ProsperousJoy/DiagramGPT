Draw the following UML diagram in UML XMI. It has 6 elements and 4 relationships.
Title: Development Diagram

Elements:
E1. Package "AppRepository"
E2. UseCase "Browse previously uploaded applications" (inside E1)
E3. Actor "Developer"
E4. UseCase "Upload new application" (inside E1)
E5. UseCase "Upload new application version" (inside E1)
E6. UseCase "Modify application metadata" (inside E1)

Relationships:
R1. Association from ? to ? "A_fejlesztő_alkalmazás feltöltése"
R2. Association from ? to ? "A_fejlesztő_új verzió feltöltése"
R3. Association from ? to ? "A_fejlesztő_metaadatok módosítása"
R4. Association from ? to ? "A_developer_browse previously uploaded applications"
