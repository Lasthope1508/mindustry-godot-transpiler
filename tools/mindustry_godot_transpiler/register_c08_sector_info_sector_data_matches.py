"""SectorInfo.sectorDataMatches(Sector) (N2640, bundled).

SectorInfo.sectorDataMatches(Sector) (core/src/mindustry/game/SectorInfo.java) is one of the seven
bundled methods of N2640 (batch C8-32,
C8-29 SLOT-A22, Tier A, the
mixed singles x7 bundle bundles into 1 slice
number: same frame style, canonical-only
java_source; N2640 ports SectorInfo.sectorDataMatches(Sector), SectorInfo.hasExport(Item), SectorInfo.getImportRates(Planet), ContentAsset.getFullPath(), Schematic.Stile.copy(), SectorInfo.ExportStat.toString(), PatchAsset.toString())):
    public boolean sectorDataMatches(Sector sector){
        if(sector.preset != null && (sector.preset.generator.map.width != lastWidth || sector.preset.generator.map.height != lastHeight)){
            return false;
        }
        return Structs.eq(sector.preset == null ? null : sector.preset.name, lastPresetName);

Bundled-slice note: this script registers ONLY
the SectorInfo.sectorDataMatches(Sector). The other six methods have
their own register scripts and merge into the
SAME N2640 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N1999 precedent); the merge
is idempotent and order preserving, so the scripts
run in draft order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/SectorInfo.java'
PROOF = '/root/C08SectorInfoSectorDataMatchesProof'
OWNER = 'SourceSectorInfoState.source_sector_info_sector_data_matches_state'
TESTS = ['test_c08_sector_info_sector_data_matches_registration', 'test_all_c08_sector_info_sector_data_matches_input_evidence_is_exact', 'test_sector_info_sector_data_matches_state', 'test_reference_graph_and_actual_c08_sector_info_sector_data_matches']
# The slice sources the N2640 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/game/SectorInfo.java',
]
EXACT_EXPRS = ['    public boolean sectorDataMatches(Sector sector){', '        if(sector.preset != null && (sector.preset.generator.map.width != lastWidth || sector.preset.generator.map.height != lastHeight)){', '        return Structs.eq(sector.preset == null ? null : sector.preset.name, lastPresetName);', 'public class SectorInfo{']
JAVA_METHOD = 'SectorInfo.sectorDataMatches(Sector)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['SectorInfo.sectorDataMatches(Sector) Windows Godot proof -- debt in GOAL.md section 5: the N2640 proof runs headless on Linux here and waits for a Windows Godot run.', 'SectorInfo.sectorDataMatches(Sector) is CLEAN, verified by the main thread (2026-12-09), no twin-register needed: java_method `SectorInfo.sectorDataMatches(Sector)` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_sector_info_sector_data_matches_state` symbols before this slice. No GD function computes this yet.', 'The other six N2640 methods (SectorInfo.hasExport(Item), SectorInfo.getImportRates(Planet), ContentAsset.getFullPath(), Schematic.Stile.copy(), SectorInfo.ExportStat.toString(), PatchAsset.toString()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the SectorInfo.sectorDataMatches(Sector).', 'The frame hands the preset presence, map dimensions and preset names already read; GD only evaluates the one-line boolean verbatim -- no live Sector object is read.', 'Structs.eq is a null-safe comparison; GD == is null-safe too, so a null preset name matches a null last preset name.']


def _merge_combined(existing, own):
    parts = [part for part in (existing or '').split('; ') if part]
    if own not in parts:
        parts.append(own)
    return '; '.join(parts)


def _merge_list(existing, own_items):
    merged = list(existing or [])
    for item in own_items:
        if item not in merged:
            merged.append(item)
    return merged


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'preset_present': a('bool', "sector.preset != null", "Whether the sector has a preset (SectorInfo.java:99)."),
        'map_width': a('int', "sector.preset.generator.map.width", "The preset map width (SectorInfo.java:99)."),
        'map_height': a('int', "sector.preset.generator.map.height", "The preset map height (SectorInfo.java:99)."),
        'last_width': a('int', "lastWidth", "The last saved map width (SectorInfo.java:99)."),
        'last_height': a('int', "lastHeight", "The last saved map height (SectorInfo.java:99)."),
        'preset_name': a('Variant', "sector.preset.name", "The preset name, or null without a preset (SectorInfo.java:102)."),
        'last_preset_name': a('Variant', "lastPresetName", "The last saved preset name (SectorInfo.java:102)."),
    }
    method_outputs = {
        'matches': a('bool', "        return Structs.eq(sector.preset == null ? null : sector.preset.name, lastPresetName);", "Whether the sector was last saved with the same preset (SectorInfo.java:98-103)."),
    }
    return method_inputs, method_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
    upstream = {}
    for source in SLICE_SOURCES:
        upstream[source] = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
    missing = []
    for expr in EXACT_EXPRS:
        if not any(expr in text for text in upstream.values()):
            missing.append(expr)
    inputs_outputs = definitions()
    total = len(EXACT_EXPRS)
    for keys in inputs_outputs:
        total += len(keys)
        for field, meta in keys.items():
            source = meta['java_source']
            text = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
            if meta['java_expr'] not in text:
                missing.append('%s: %s' % (field, meta['java_expr']))
    if missing:
        for expr in missing:
            print('MISSING: %s' % expr)
        print('%d/%d exprs present' % (total - len(missing), total))
        return 1
    print('%d/%d exprs present' % (total, total))
    return 0


def main():
    symbols = {}
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2640', OWNER, 'source_sector_info_sector_data_matches', JAVA_FILE, 'mindustry.game.SectorInfo', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SectorInfo.sectorDataMatches(Sector) state from core/src/mindustry/game/SectorInfo.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SectorInfo.sectorDataMatches(Sector) state from core/src/mindustry/game/SectorInfo.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2640', {})
    source_symbols.upsert_source_slice(GODOT, 'N2640', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.SectorInfo'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), OWNER),
        exact_exprs=_merge_list(existing.get('exact_exprs', []), EXACT_EXPRS),
        source_symbols=_merge_list(existing.get('source_symbols', []), all_names),
        tests=_merge_list(existing.get('tests', []), TESTS),
        runtime_proof=_merge_combined(existing.get('runtime_proof', ''), PROOF),
        deferred_exprs=_merge_list(existing.get('deferred_exprs', []), DEFERRED),
    ))

    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.write_source_symbol_audit_report(GODOT)
    manifest = json.loads((GODOT / 'src/generated/source_ssot_modules.json').read_text(encoding='utf-8'))
    modules = manifest['modules']
    new_owners = {definition[1] for definition in entries}
    for name, module in modules.items():
        if module.get('canonical_module') == 'api_contracts':
            selected = source_ssot.build_extension_shard(GODOT, name)[module['root_key']]
            if new_owners.intersection(selected):
                optional = module.setdefault('optional_mirror_fields', [])
                if 'return_type' not in optional:
                    optional.append('return_type')
    source_ssot.write_registered_json(GODOT, 'module_manifest', manifest)
    for canonical in ['slice_ledger', 'api_contracts', 'state_schema', 'registry', 'audit_report', 'module_manifest']:
        for name, module in modules.items():
            if module.get('canonical_module') == canonical:
                source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))


if __name__ == '__main__':
    if '--verify' in sys.argv:
        sys.exit(verify())
    main()
