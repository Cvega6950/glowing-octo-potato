#!/bin/bash
# Rebuild the whole hack. Usage: ./build.sh <Expansion checkout> <Expansion source checkout>
# Expansion:  https://github.com/Aqua-0/PokemonUSUMExpansion
# Its source: https://github.com/Aqua-0/Gen-Vii-Expansion-Source
set -e
cd "$(dirname "$0")"
EXP=${1:?folder of PokemonUSUMExpansion}; IDS=${2:?folder of Gen-Vii-Expansion-Source}/docs/ids
rm -rf out && mkdir -p out
for v in UltraSun_v1.0 UltraSun_v1.2 UltraMoon_v1.0 UltraMoon_v1.2; do
    python3 -I tools/match_forms.py "$EXP/$v/romfs/a" "$IDS" work > /dev/null
    python3 -I tools/convert.py "$EXP/$v/romfs/a" "$IDS" work "out/$v/romfs/a" out/changes | head -1
    python3 -I tools/items.py "$EXP/$v/romfs/a" "out/$v/romfs/a" out/changes | tail -1
    python3 tools/patch_code.py "$EXP/$v" "out/$v"
done
python3 tools/test_code.py "$EXP" out
