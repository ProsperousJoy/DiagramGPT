#!/usr/bin/env python3
"""Build the 12 umlpub-uml_class task folders from downloaded public sample-database schemas.

Usage: python3 data/sources/uml_public/make_tasks.py DOWNLOAD_DIR
  DOWNLOAD_DIR holds the files fetched by the URLs in data/sources/uml_public/README.md
  (sakila-db/sakila-schema.sql, northwind.sql, chinook_mysql.sql, hr_create.sql, employees.sql,
  aw_instawdb.sql).

Writes data/tasks/umlpub-uml_class-<schema>-<part>/{task.json,key.json}. prompt.en.md is
written by hand from the printed summary (run with --summary to print the class/association
listing that the prompts are based on). Never writes prompt.id.md or label_id.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import schema_to_key as s  # noqa: E402

LIC = {
    "sakila": ("BSD-style (Oracle/MySQL sample, see header of sakila-schema.sql)",
               "https://downloads.mysql.com/docs/sakila-db.zip (sakila-db/sakila-schema.sql)"),
    "northwind": ("Ms-PL (Microsoft Public License, see LICENSE of pthom/northwind_psql)",
                  "https://raw.githubusercontent.com/pthom/northwind_psql/master/northwind.sql"),
    "chinook": ("MIT (Luis Rocha, see LICENSE.md of lerocha/chinook-database)",
                "https://raw.githubusercontent.com/lerocha/chinook-database/master/ChinookDatabase/DataSources/Chinook_MySql.sql"),
    "hr": ("Oracle sample schema permissive grant (MIT-style, see LICENSE.txt of oracle-samples/db-sample-schemas)",
           "https://raw.githubusercontent.com/oracle-samples/db-sample-schemas/main/human_resources/hr_create.sql"),
    "employees": ("CC BY-SA 3.0 (see README of datacharmer/test_db)",
                  "https://raw.githubusercontent.com/datacharmer/test_db/master/employees.sql"),
    "adventureworks": ("MIT (microsoft/sql-server-samples repository licence; LICENSE file not retrievable at build time, re-check)",
                       "https://raw.githubusercontent.com/microsoft/sql-server-samples/master/samples/databases/adventure-works/oltp-install-script/instawdb.sql"),
}

SAKILA_ALL = None
AW_PRODUCTION_SCHEMA = ["BillOfMaterials", "Culture", "Document", "Illustration", "Location", "Product",
                        "ProductCategory", "ProductCostHistory", "ProductDescription", "ProductInventory",
                        "ProductListPriceHistory", "ProductModel", "ProductModelIllustration",
                        "ProductModelProductDescriptionCulture", "ProductPhoto", "ProductProductPhoto",
                        "ProductReview", "ProductSubcategory", "ScrapReason", "TransactionHistory",
                        "TransactionHistoryArchive", "UnitMeasure", "WorkOrder", "WorkOrderRouting",
                        "ProductDocument", "ProductVendor", "PurchaseOrderHeader", "PurchaseOrderDetail",
                        "Vendor", "ShipMethod"]

# (task part, schema key, file, tables or None for the whole schema)
TASKS = [
    ("whole", "sakila", "sakila_x/sakila-db/sakila-schema.sql", None),
    ("whole", "northwind", "northwind.sql", None),
    ("whole", "chinook", "chinook_mysql.sql", None),
    ("whole", "hr", "hr_create.sql", None),
    ("whole", "employees", "employees.sql", None),
    ("sales-orders", "adventureworks", "aw_instawdb.sql", [
        "SalesOrderHeader", "SalesOrderDetail", "SalesOrderHeaderSalesReason", "SalesReason",
        "SalesTaxRate", "SpecialOffer", "SpecialOfferProduct", "ShoppingCartItem", "CreditCard",
        "Currency", "CurrencyRate", "CountryRegionCurrency", "Customer", "Store", "SalesTerritory",
        "Product"]),
    ("sales-people", "adventureworks", "aw_instawdb.sql", [
        "SalesPerson", "SalesPersonQuotaHistory", "SalesTerritory", "SalesTerritoryHistory", "Store",
        "Customer", "Employee", "Person", "BusinessEntity", "SalesOrderHeader", "CountryRegion",
        "StateProvince", "Address"]),
    ("person-contacts", "adventureworks", "aw_instawdb.sql", [
        "BusinessEntity", "Person", "Password", "EmailAddress", "PersonPhone", "PhoneNumberType",
        "BusinessEntityContact", "ContactType", "Address", "AddressType", "BusinessEntityAddress",
        "StateProvince", "CountryRegion", "CreditCard", "PersonCreditCard"]),
    ("hr-purchasing", "adventureworks", "aw_instawdb.sql", [
        "Department", "Employee", "EmployeeDepartmentHistory", "EmployeePayHistory", "JobCandidate",
        "Shift", "Person", "BusinessEntity", "PurchaseOrderHeader", "PurchaseOrderDetail", "Vendor",
        "ProductVendor", "ShipMethod", "Product", "UnitMeasure"]),
    ("product-catalog", "adventureworks", "aw_instawdb.sql", [
        "Product", "ProductCategory", "ProductSubcategory", "ProductModel", "ProductDescription",
        "ProductModelProductDescriptionCulture", "Culture", "ProductPhoto", "ProductProductPhoto",
        "ProductReview", "ProductCostHistory", "ProductListPriceHistory", "UnitMeasure",
        "Illustration", "ProductModelIllustration", "Document", "ProductDocument"]),
    ("production-manufacturing", "adventureworks", "aw_instawdb.sql", [
        "BillOfMaterials", "Product", "ProductModel", "ProductInventory", "Location", "ScrapReason",
        "TransactionHistory", "TransactionHistoryArchive", "WorkOrder", "WorkOrderRouting",
        "UnitMeasure", "ProductCostHistory", "ProductSubcategory"]),
    ("production-purchasing", "adventureworks", "aw_instawdb.sql", AW_PRODUCTION_SCHEMA),
]

URL_BASE = {
    "sakila": "https://downloads.mysql.com/docs/sakila-db.zip",
}


def task_id(schema, part):
    return f"umlpub-uml_class-{schema}-{part}".lower()


def difficulty(n):
    return "S" if n <= 10 else "M" if n <= 25 else "L"


def build(dl: Path):
    cache = {}
    out = []
    for part, schema, rel, tables in TASKS:
        if rel not in cache:
            cache[rel] = s.parse_schema((dl / rel).read_text(encoding="utf-8", errors="replace"))
        parsed = cache[rel]
        key, junction = s.build_key(parsed, tables)
        lic, url = LIC[schema]
        short = schema
        subset = "all tables" if tables is None else "tables: " + ", ".join(tables)
        tid = task_id(short, part)
        folder = ROOT / "data" / "tasks" / tid
        folder.mkdir(parents=True, exist_ok=True)
        n = len(key["nodes"])
        task = {"id": tid, "diagram_type": "uml_class", "source": "uml_public", "case_id": None,
                "difficulty": difficulty(n),
                "origin": f"{url}; schema subset: {subset}",
                "license": lic}
        (folder / "task.json").write_text(json.dumps(task, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (folder / "key.json").write_text(json.dumps(key, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        out.append((tid, n, len(key["edges"]), junction))
    return out


def summary(dl: Path):
    """Print the nodes/edges of every task for writing the prompts."""
    for part, schema, rel, tables in TASKS:
        parsed = s.parse_schema((dl / rel).read_text(encoding="utf-8", errors="replace"))
        key, _ = s.build_key(parsed, tables)
        print(f"=== {task_id(schema, part)}  ({len(key['nodes'])} nodes, {len(key['edges'])} edges)")
        byid = {n["id"]: n["label"] for n in key["nodes"]}
        for n in key["nodes"]:
            print(f"  CLASS {n['label']}: {'; '.join(a for a in n['attributes'])}")
        for e in key["edges"]:
            lab = f" [{e['label']}]" if e["label"] else ""
            print(f"  ASSOC {byid[e['source']]} -> {byid[e['target']]}{lab}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    dl = Path(sys.argv[1])
    if sys.argv[-1] == "--summary" or "--summary" in sys.argv:
        summary(dl)
    else:
        for row in build(dl):
            print("%-50s nodes=%2d edges=%2d junctions=%s" % (row[0], row[1], row[2], sorted(row[3])))
