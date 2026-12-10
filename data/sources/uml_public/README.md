# uml_public: uml_class tasks reverse-engineered from public sample-database schemas

Source id `uml_public` (task.json `source`). Answer keys are correct by construction: each
class and association is read mechanically from the `CREATE TABLE` / `ALTER TABLE` statements
of a published sample database. Nothing is drawn by hand.

## Files

- `fetch.sh DEST`: downloads the schema files listed below into a new, empty `DEST`.
- `schema_to_key.py`: parser and converter (SQL DDL -> uml_class key.json). `--list` prints
  classes/junctions/FKs for a schema, `--tables a,b,c` builds a subset.
- `make_tasks.py DEST [--summary]`: builds the 12 `data/tasks/umlpub-uml_class-*` folders
  (`task.json`, `key.json`). `--summary` prints the classes and associations that the
  hand-written `prompt.en.md` files are based on. Prompts are not generated.

## Schemas, URLs and licences

| Schema | Used as | File | Licence | URL |
| --- | --- | --- | --- | --- |
| Sakila (MySQL sample, 16 tables) | whole | `sakila-db/sakila-schema.sql` in sakila-db.zip | BSD-style (copyright header of the file) | https://downloads.mysql.com/docs/sakila-db.zip |
| Northwind, PostgreSQL port (14 tables) | whole | `northwind.sql` | Ms-PL (LICENSE of the repo; original Microsoft sample) | https://raw.githubusercontent.com/pthom/northwind_psql/master/northwind.sql |
| Chinook, MySQL script (11 tables) | whole | `ChinookDatabase/DataSources/Chinook_MySql.sql` | MIT (Luis Rocha, LICENSE.md) | https://raw.githubusercontent.com/lerocha/chinook-database/master/ChinookDatabase/DataSources/Chinook_MySql.sql |
| Oracle HR sample (7 tables) | whole | `human_resources/hr_create.sql` | Oracle sample-schema permissive grant (MIT-style, LICENSE.txt) | https://raw.githubusercontent.com/oracle-samples/db-sample-schemas/main/human_resources/hr_create.sql |
| MySQL "employees" sample (6 tables) | whole | `employees.sql` | CC BY-SA 3.0 (README). Share-alike: prompts and keys derived from it inherit CC BY-SA 3.0; attribution required | https://raw.githubusercontent.com/datacharmer/test_db/master/employees.sql |
| AdventureWorks OLTP 2017+ install script (71 tables, `dbo` utility tables excluded from subsets) | 7 subsets | `samples/databases/adventure-works/oltp-install-script/instawdb.sql` | MIT (microsoft/sql-server-samples). The repository LICENSE file could not be retrieved while building; re-check before release | https://raw.githubusercontent.com/microsoft/sql-server-samples/master/samples/databases/adventure-works/oltp-install-script/instawdb.sql |

Verified counts: every FK clause in each file was parsed (Sakila 22, Northwind 13, Chinook 11,
Oracle HR 10, employees 6, AdventureWorks 90), matching grep counts of `FOREIGN KEY`/`REFERENCES`.

## The 12 tasks

| Task id | Nodes | Edges | Diff | Scope |
| --- | --- | --- | --- | --- |
| umlpub-uml_class-sakila-whole | 14 | 19 | M | whole |
| umlpub-uml_class-northwind-whole | 12 | 11 | M | whole |
| umlpub-uml_class-chinook-whole | 10 | 10 | S | whole |
| umlpub-uml_class-hr-whole | 7 | 10 | S | whole |
| umlpub-uml_class-employees-whole | 6 | 6 | S | whole |
| umlpub-uml_class-adventureworks-sales-orders | 14 | 13 | M | Sales orders, pricing, customers |
| umlpub-uml_class-adventureworks-sales-people | 13 | 20 | M | sales staff, quotas, territories |
| umlpub-uml_class-adventureworks-person-contacts | 14 | 14 | M | Person schema: people, contacts, addresses |
| umlpub-uml_class-adventureworks-hr-purchasing | 15 | 17 | M | HumanResources and vendor purchasing |
| umlpub-uml_class-adventureworks-product-catalog | 15 | 14 | M | product categories, models, prices, photos, documents |
| umlpub-uml_class-adventureworks-production-manufacturing | 13 | 13 | M | bills of materials, inventory, work orders |
| umlpub-uml_class-adventureworks-production-purchasing | 28 | 30 | L | Production schema plus vendor purchasing |

Subset tables are listed in each task's `task.json` `origin` field.

## Conversion rules (schema_to_key.py)

1. Comments are stripped (`--`, `#`, `/* */`, SQL*Plus `rem`/`prompt`/`set` lines); quoted
   strings and identifiers are kept. Statements are split on `;` and on T-SQL `GO` lines.
   Only `CREATE TABLE` and `ALTER TABLE` statements are read.
2. Each `CREATE TABLE` becomes a class (`type: class`, `abstract` not used). Label = singular
   PascalCase of the table name: parts split on `_` are capitalised, and the last part is
   singularised (`customer_demographics` -> `CustomerDemographic`, `order_details` ->
   `OrderDetail`, `us_states` -> `UsState`, `BillOfMaterials` -> `BillOfMaterial`).
   Attributes = non-FK columns as `name: Type` (type text as written; computed columns are
   `computed`).
3. Each `FOREIGN KEY ... REFERENCES` (inline or in `ALTER TABLE`) becomes an association with
   source = referencing class, target = referenced class, label `""`. Two FKs from one table to
   the same table give one edge. Self-references (Employee reports to Employee) are kept as
   self-associations.
4. Junction table = exactly 2 FKs, nothing references it, and every column is an FK column
   apart from audit columns (`last_update`, `ModifiedDate`, `rowguid`, `created_at`,
   `updated_at`, ...). It becomes one association between the two classes, with the junction
   table name as label. Junction status is decided on the full schema, so a junction with one
   end outside a subset is dropped.
5. A table referenced by another FK is never a junction (for example AdventureWorks
   `SpecialOfferProduct`, referenced by `SalesOrderDetail`).
6. Subsets keep only classes in the subset and edges whose two ends are both included.
7. `label_id` is `""` and `label_id` of edges is `""` until an Indonesian prompt exists.
   Node `type` is always `class`; all edges are `association`; `order` is null.

## Deviations and caveats

- Sakila and Northwind have at most 40 classes, so each is one whole-schema task, as the rule
  says. The Sakila "film catalogue" / "rental and payment" split from the brief was not used
  for that reason.
- Five small or medium schemas are whole, so the seven AdventureWorks subsets carry the
  "split" requirement. Their subject boundaries follow the schema's own groups (Sales,
  Person, HumanResources/Purchasing, Production), with some overlap between subsets.
- Prompts are hand-written in English from the printed class/association summary and checked
  with `tools/check_coverage.py` and by checking that each association is named in a sentence
  with both of its classes. They do not mention tables, SQL, foreign keys, XML or draw.io.
- The `dbo` utility tables (DatabaseLog, ErrorLog, AWBuildVersion) are not in any subset.
- Labels for junction-like associations use the table name verbatim (for example
  `customer_customer_demo`, `PlaylistTrack`), as specified.
