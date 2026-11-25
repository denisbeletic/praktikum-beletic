#!/usr/bin/env bash
# Provjerava sve servise iz compose.yaml.
# Pokretanje: ./scripts/healthcheck.sh
# Exit code: 0 = svi servisi rade, 1 = barem jedan servis ne radi.

set -euo pipefail

SERVICE_NAMES=(
    "api"
    "postgres"
    "redis"
)

SERVICE_CHECKS=(
    "http://localhost:8000/health"
    "docker compose exec -T postgres pg_isready -h 127.0.0.1 -q"
    "docker compose exec -T redis redis-cli ping"
)

fails=0

cd "$(dirname "$0")/.."

for index in "${!SERVICE_NAMES[@]}"; do
    name="${SERVICE_NAMES[$index]}"
    check="${SERVICE_CHECKS[$index]}"

    if [[ $check == http* ]]; then
        check="curl -fsS --max-time 3 $check"
    fi

    echo "$0: Provjeravam $name health..."

    # sve što se upiše u /dev/null se automatski briše
    if bash -c "$check" >/dev/null 2>/dev/null; then
        echo "$0: $name -> OK"   # ovaj dio se pokreće ako gornji command vrati 0
    else
        echo "$0: $name -> FAIL" # inače se ovaj dio pokrene
        fails=$((fails + 1))
    fi

    echo ""
done

if [ "$fails" -eq 0 ]; then
    echo "$0: Svi servisi su healthy (OK)."
    exit 0
else 
    echo "$0: $fails servis(a) nisu healthy (FAILED)."
    exit 1
fi