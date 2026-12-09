"""SectorInfo.importStats(Planet) (N2647, bundled).

SectorInfo.importStats(Planet) (core/src/mindustry/game/SectorInfo.java) is one of the five
bundled methods of N2647 (batch C8-34,
C8-29 SLOT-B14, Tier B, the
SectorInfo + objectives x5 bundle bundles into 1 slice
number: same frame style, canonical-only
java_source; N2647 ports SectorInfo.exportRates(), SectorInfo.anyExports(), SectorInfo.importStats(Planet), MapObjectives.DestroyBlocksObjective.progress(), MapObjectives.TimerObjective.text()):
    public ObjectMap<Item, ExportStat> importStats(Planet planet){
        ObjectMap<Item, ExportStat> imports = new ObjectMap<>();
        eachImport(planet, sector -> sector.info.export.each((item, stat) -> imports.get(item, ExportStat::new).mean += stat.mean));
        return imports;
    }

Bundled-slice note: this script registers ONLY
the SectorInfo.importStats(Planet). The other four methods have
their own register scripts and merge into the
SAME N2647 ledger entry (combined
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
PROOF = '/root/C08SectorInfoImportStatsProof'
OWNER = 'SourceSectorInfoState.source_sector_info_import_stats_state'
TESTS = ['test_c08_sector_info_import_stats_registration', 'test_all_c08_sector_info_import_stats_input_evidence_is_exact', 'test_sector_info_import_stats_state', 'test_reference_graph_and_actual_c08_sector_info_import_stats']
# The slice sources the N2647 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/game/SectorInfo.java',
]
EXACT_EXPRS = ['    public ObjectMap<Item, ExportStat> importStats(Planet planet){', '        eachImport(planet, sector -> sector.info.export.each((item, stat) -> imports.get(item, ExportStat::new).mean += stat.mean));', 'public class SectorInfo{']
JAVA_METHOD = 'SectorInfo.importStats(Planet)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['SectorInfo.importStats(Planet) Windows Godot proof -- debt in GOAL.md section 5: the N2647 proof runs headless on Linux here and waits for a Windows Godot run.', 'SectorInfo.importStats(Planet) is CLEAN, verified by the main thread (2026-12-09), no twin-register needed: java_method `SectorInfo.importStats(Planet)` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_sector_info_import_stats_state` symbols before this slice. No GD function computes this yet.', 'The other four N2647 methods (SectorInfo.exportRates(), SectorInfo.anyExports(), MapObjectives.DestroyBlocksObjective.progress(), MapObjectives.TimerObjective.text()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the SectorInfo.importStats(Planet).', 'eachImport is a live sector walk (reads planet sectors); the frame hands the walked sectors precomputed as {exports: [{item, mean}]} arrays -- GD only sums the means per item.', 'Java ObjectMap get-or-new then += mean: a fresh ExportStat starts at mean 0, so GD `imports.get(item, 0.0) + mean` is the exact same accumulation.']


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
        'sectors': a('Array', '        eachImport(planet, sector -> sector.info.export.each((item, stat) -> imports.get(item, ExportStat::new).mean += stat.mean));', 'The precomputed import sectors, each with its export entries {item, mean} (SectorInfo.java:340).'),
    }
    method_outputs = {
        'imports': a('Dictionary', '        return imports;', 'The item -> summed-mean import map (SectorInfo.java:341).')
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
        ('N2647', OWNER, 'source_sector_info_import_stats', JAVA_FILE, 'mindustry.game.SectorInfo', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SectorInfo.importStats(Planet) state from core/src/mindustry/game/SectorInfo.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SectorInfo.importStats(Planet) state from core/src/mindustry/game/SectorInfo.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2647', {})
    source_symbols.upsert_source_slice(GODOT, 'N2647', dict(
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
