"""Map.setHighScore(int) register (N2744, bundled).

Map.setHighScore(int) (core/src/mindustry/maps/Map.java) is one of the six bundled methods of N2744
(batch C8-53 slice 4/5, research C8-36 SLOT-B9, Tier B, CANONICAL-ONLY).
Frame: settings-put descriptor: GD builds the hiscore key from file name without extension plus the steamid tag (empty default) and emits the put op; no live settings access.

NOT a twin-register: java_method `Map.setHighScore(int)` is 0-hit in the ledger
(exact, shorthand and raw-type forms) and every distinctive body line is
0-hit as a full exact_expr line, so the decl+body pair is clean. The
registry has 0 `source_map_set_high_score_state` symbols before this slice.

Bundled-slice note: this script registers ONLY Map.setHighScore(int). The other
methods of N2744 have their own register scripts and merge into the SAME
N2744 ledger entry (combined java_method / godot_owner / runtime_proof
joined with "; ", the N1800/N1999 precedent); the merge is idempotent and
order preserving, so the scripts run in draft order. CANONICAL-ONLY: no
java_source is under /type/, so NO mirror contract is created in the type
JSONs for this bundle. Stem follows the SourceMapState home
convention (source_ prefix, _state suffix), not the bare draft stem.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/Map.java'
JAVA_CLASS = 'mindustry.maps.Map'
PROOF = '/root/C08MapSetHighScoreProof'
OWNER = 'SourceMapState.source_map_set_high_score_state'
PREFIX = 'source_map_set_high_score_state'
TESTS = ['test_c08_map_set_high_score_registration', 'test_all_c08_map_set_high_score_input_evidence_is_exact', 'test_map_set_high_score_state', 'test_reference_graph_and_actual_c08_map_set_high_score']
SLICE_SOURCES = ['core/src/mindustry/maps/Map.java']
EXACT_EXPRS = ['    public void setHighScore(int score){', '        Core.settings.put("hiscore" + file.nameWithoutExtension() + tags.get("steamid", ""), score);']
JAVA_METHOD = 'Map.setHighScore(int)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Map.setHighScore(int) Windows Godot proof -- debt in GOAL.md section 5: the N2744 proof runs headless on Linux here and waits for a Windows Godot run.', 'Map.setHighScore(int) is CLEAN, verified at HEAD 62dee52d: java_method exact/shorthand/raw-type 0-hit in the ledger and every distinctive body line 0-hit as a full exact_expr line, so the decl+body pair is clean. Registry stem source_map_set_high_score_state 0-hit before this slice. No twin-register needed.', 'Frame: settings-put descriptor: GD builds the hiscore key from file name without extension plus the steamid tag (empty default) and emits the put op; no live settings access. (research C8-36 SLOT-B9 descriptor-frame).', 'The other methods of the N2744 bundle (Map.setHighScore(int), Map.applyRules(Gamemode), Map.filters(), Maps.removeMap(Map), Maps.queueNewPreview(Map), Maps.findFile(String)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Map.setHighScore(int).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2744.', 'Stem source_map_set_high_score_state follows the SourceMapState home convention (source_ prefix, _state suffix), not the bare draft stem.']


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
        'file_name_without_extension': a('String', '        Core.settings.put("hiscore" + file.nameWithoutExtension() + tags.get("steamid", ""), score);', 'File name without extension, precomputed from the map file.'),
        'tags': a('Dictionary', '        Core.settings.put("hiscore" + file.nameWithoutExtension() + tags.get("steamid", ""), score);', 'Tag map; only the steamid entry is read, empty-string default.'),
        'score': a('int', '    public void setHighScore(int score){', 'Score written to settings.'),
    }
    method_outputs = {
        'settings_key': a('String', '        Core.settings.put("hiscore" + file.nameWithoutExtension() + tags.get("steamid", ""), score);', 'Built hiscore settings key.'),
        'score': a('int', '        Core.settings.put("hiscore" + file.nameWithoutExtension() + tags.get("steamid", ""), score);', 'Score echoed for the put.'),
        'ops': a('Array', '        Core.settings.put("hiscore" + file.nameWithoutExtension() + tags.get("steamid", ""), score);', 'Settings put op descriptor.'),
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
        ('N2744', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2744', {})
    source_symbols.upsert_source_slice(GODOT, 'N2744', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), JAVA_CLASS),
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
