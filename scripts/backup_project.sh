#!/usr/bin/env bash
# Kreira backup project foldera svakih sat vremena pomoću cron-a. Briše backup-e starije od 7 dana.
# Pokretanje: ./scripts/backup_project.sh
# Exit code: 0 = backup uspješno kreiran, 1 = backup se nije mogao kreirati.

set -euo pipefail

failed=0
target_direktorij="$HOME/praktikum-beletic"
destination="$HOME/praktikum-beletic/project_backups"
keep_days="7"

# Provjera ako postoji direktorij unutar kojeg će se nalaziti svi backup-s
if [[ ! -d "$destination" ]]; then
    echo "$0: Ne postoji navedeni direktorij za backup."
    echo "$0: Kreiram '$destination'..."
    mkdir "$destination"
fi

# Provjera ako postoji target direktorij za koji želimo backup kreirati
if [[ -d "$target_direktorij" ]]; then
    echo "$0: Target direktorij '$target_direktorij' postoji."
else
    echo "$0: ERROR - Target direktorij '$target_direktorij' ne postoji. Nije moguće kreirati backup."
    status="FAIL"
    failed=1
    exit "$failed"
fi

# Arhiviranje nove arhive
archive="$destination/backup-$(date '+%F').tar.gz"
tar -czf "$archive" \
    --exclude="praktikum-beletic/project_backups" \
    -C "$target_direktorij/.." praktikum-beletic
status="SUCCESS"
echo "$0: $(date '+%F %T') - Backup: $status, arhiva: $archive"

# Brisanje starih arhivi
echo "$0: $(date '+%F %T') - Brisanje sljedećih datoteka (prazno ako se ništa ne briše)..."
find "$destination" -name "*.tar.gz" -type f -mtime +"$keep_days" -print -delete

exit "$failed"