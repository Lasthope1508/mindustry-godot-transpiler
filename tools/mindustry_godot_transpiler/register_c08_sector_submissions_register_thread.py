"""SectorSubmissions.registerThread(int, String) register (N2722, bundled).

SectorSubmissions.registerThread(int, String) (core/src/mindustry/maps/SectorSubmissions.java) is one of the six bundled
methods of N2722 (batch C8-49, C8-35 SLOT-B8, Tier B, CANONICAL-ONLY).
Frame (draft C8-35 SLOT-B8): the sector id, the thread link and the threadMap descriptor; GD puts a fresh MapSubmission descriptor (empty author and mapFileLink) over any existing entry, exactly like the Java put of a new instance. The static initializer table of registerThread calls is NOT ported.

NOT a twin-register: java_method `SectorSubmissions.registerThread(int, String)` is 0-hit in the ledger (exact,
shorthand and raw-type forms checked, overloads distinguished) and every distinctive body line is
0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry
has 0 `source_sector_submissions_register_thread_state` symbols before this slice. No twin-register needed.
Slice sources for the method itself: core/src/mindustry/maps/SectorSubmissions.java.

Bundled-slice note: this script registers ONLY SectorSubmissions.registerThread(int, String). The other
five methods of N2722 (SectorSubmissions.getSectorThread(Sector); SectorSubmissions.registerSerpuloSector(int, String, String); SectorSubmissions.registerSerpuloSector(int, String, String, int, float); Universe.updateNetSeconds(int); Universe.seconds()) have their own register scripts
and merge into the SAME N2722 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/SectorSubmissions.java'
PROOF = '/root/C08SectorSubmissionsRegisterThreadProof'
OWNER = 'SourceMapsState.source_sector_submissions_register_thread_state'
TESTS = ['test_c08_sector_submissions_register_thread_registration', 'test_all_c08_sector_submissions_register_thread_input_evidence_is_exact', 'test_sector_submissions_register_thread_state', 'test_reference_graph_and_actual_c08_sector_submissions_register_thread']
SLICE_SOURCES = ['core/src/mindustry/maps/SectorSubmissions.java']
EXACT_EXPRS = ['    static void registerThread(int id, String link){', '        var sub = new MapSubmission();', '        sub.threadLink = link;', '        threadMap.put(Planets.serpulo.sectors.get(id), sub);', '    }']
JAVA_METHOD = 'SectorSubmissions.registerThread(int, String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['SectorSubmissions.registerThread(int, String) Windows Godot proof -- debt in GOAL.md section 5: the N2722 proof runs headless on Linux here and waits for a Windows Godot run.', 'SectorSubmissions.registerThread(int, String) is CLEAN, verified at HEAD 0cccf767: java_method `SectorSubmissions.registerThread(int, String)` is 0-hit in the ledger (exact, shorthand and raw-type forms; overloads distinguished) and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. No twin-register needed.', 'Frame (draft C8-35 SLOT-B8): the sector id, the thread link and the threadMap descriptor; GD puts a fresh MapSubmission descriptor (empty author and mapFileLink) over any existing entry, exactly like the Java put of a new instance. The static initializer table of registerThread calls is NOT ported.', 'The other five methods of the N2722 bundle (SectorSubmissions.getSectorThread(Sector); SectorSubmissions.registerSerpuloSector(int, String, String); SectorSubmissions.registerSerpuloSector(int, String, String, int, float); Universe.updateNetSeconds(int); Universe.seconds()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY SectorSubmissions.registerThread(int, String).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2722.', 'The SectorSubmissions static initializer table of registerThread calls and registerSectors() literal table are NOT ported (draft C8-35 SLOT-B8 conditional).']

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
        'sector_id': a('int', '    static void registerThread(int id, String link){', 'Frame field sector_id of SectorSubmissions.registerThread(int, String).'),
        'link': a('String', '    static void registerThread(int id, String link){', 'Frame field link of SectorSubmissions.registerThread(int, String).'),
        'thread_map': a('Dictionary', '    static void registerThread(int id, String link){', 'Frame field thread_map of SectorSubmissions.registerThread(int, String).'),
    }
    method_outputs = {
        'thread_map': a('Dictionary', '        threadMap.put(Planets.serpulo.sectors.get(id), sub);', 'Frame field thread_map of SectorSubmissions.registerThread(int, String).'),
    }
    return method_inputs, method_outputs


def verify():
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
        ('N2722', OWNER, 'source_sector_submissions_register_thread', JAVA_FILE, 'mindustry.maps.SectorSubmissions', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SectorSubmissions.registerThread(int, String) state from SectorSubmissions.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SectorSubmissions.registerThread(int, String) state from SectorSubmissions.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2722', {})
    source_symbols.upsert_source_slice(GODOT, 'N2722', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.SectorSubmissions'),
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
