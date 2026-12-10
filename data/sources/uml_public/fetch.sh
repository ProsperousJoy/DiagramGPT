#!/usr/bin/env bash
# Download the public sample-database schemas used by make_tasks.py into DEST (must be new or empty).
# Usage: bash data/sources/uml_public/fetch.sh DEST
set -euo pipefail
DEST="${1:?usage: fetch.sh DEST}"
mkdir -p "$DEST"
R=https://raw.githubusercontent.com
curl -sSLf -o "$DEST/sakila.zip" https://downloads.mysql.com/docs/sakila-db.zip
python3 -I -c "import zipfile,sys; zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])" "$DEST/sakila.zip" "$DEST/sakila_x"
curl -sSLf -o "$DEST/northwind.sql" $R/pthom/northwind_psql/master/northwind.sql
curl -sSLf -o "$DEST/nw_LICENSE.txt" $R/pthom/northwind_psql/master/LICENSE
curl -sSLf -o "$DEST/chinook_mysql.sql" $R/lerocha/chinook-database/master/ChinookDatabase/DataSources/Chinook_MySql.sql
curl -sSLf -o "$DEST/chinook_LICENSE.md" $R/lerocha/chinook-database/master/LICENSE.md
curl -sSLf -o "$DEST/hr_create.sql" $R/oracle-samples/db-sample-schemas/main/human_resources/hr_create.sql
curl -sSLf -o "$DEST/hr_LICENSE.txt" $R/oracle-samples/db-sample-schemas/main/LICENSE.txt
curl -sSLf -o "$DEST/employees.sql" $R/datacharmer/test_db/master/employees.sql
curl -sSLf -o "$DEST/emp_README.md" $R/datacharmer/test_db/master/README.md
curl -sSLf -o "$DEST/aw_instawdb.sql" $R/microsoft/sql-server-samples/master/samples/databases/adventure-works/oltp-install-script/instawdb.sql
echo "downloaded to $DEST"
