Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 6 hubungan.
Judul: Context

Elemen:
E1. Label "Environment (prod/dev) Docroot (add a foldername to the URI because of a proxy) Staticroot (location of static data, defaults to docroot or /) Version (version number of the LDT) Timestamp (build timestamp of the LDT) Sparql (public sparql endpoint yes/no) Configuration-endpoint (sparql endpoint for fetching the LDT configuration) Local-endpoint (default sparql endpoint for fetching data) Title (browser title for a particular stage, defaults to "Linked Data Theatre") Querycache (whether to cache the configuration, yes/none) Cache (wether to cache to response, yes/none)"
E2. DataObject "Theatre context"
E3. Label "URL (the original URL) Request-hash (an MD5 hash of the request) Language (the first language as presented in the accept-language header) User (when authentication has been performed) User-role (user role after authentication as specified) Format (requested mime-type, as part of extension, format URL-parameter or accept-header) Domain (the URL domain, to find the corresponding site) Subdomain (first part after the URL domain, to find a possible stage) Parameters (key/value, except the subject, format, representation and date parameters) Attributes (key/value)"
E4. DataObject "Context (part of request body)"
E5. DataObject "Request context"
E6. Label "Representation-graph (the graph that contains the configuration) Query (the part of the URL that identifies a query) Subject (the dereferenced URI, or the value of the subject URL-parameter) Docsubject (the actual URL or the value of the subject URL-parameter) Upload-file (path to uploaded file, and request method (PUT/POST))"
E7. DataObject "Derived context"

Hubungan:
R1. Composition dari E4 ke E2
R2. Composition dari E4 ke E5
R3. Composition dari E4 ke E7
R4. Line dari E1 ke E2
R5. Line dari E3 ke E5
R6. Line dari E6 ke E7
