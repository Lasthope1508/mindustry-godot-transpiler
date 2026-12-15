"""Map.rules(Rules) (N2803, bundled).

Map.rules(Rules) is one of the six methods of N2803
(research C8-39 SLOT-B8, canonical-only --
maps/ has no /type/, nothing mirrors into the type
JSONs).

MAIN THREAD XÁC NHẬN conditional file-descriptor frame khi cấp số 2026-12-16 (tiền lệ N2723/N2790/N2793); Map.rules(Rules) F2-adjacent ĐƯỢC XÁC NHẬN RIÊNG: JsonIO chỉ callee-result + tags hack mô hình descriptor, KHÔNG port thân F2 (cùng hình dạng readMeta N2797/writeRules N2796) -- recorded here and in deferred.

Frame: JsonIO callee-result descriptor (F2 body not ported); tags hack replacement verbatim in GD, serpulo+scorching to erekir, null planet to serpulo, empty spawns to waves callee result, read failure logs and returns fresh Rules.

GD home: stem convention -- SourceMapState.gd in Java order (rules_with_rules after rules() 97, before filters 121).

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD ad330384 (2026-12-16) verified the
java_method exact 0-hit in the ledger
(whitespace-normalized, `(` terminator; prefix hits
are other overloads N2763 saveMap 1-arg / N2784
rules() 0-arg), the decl+body pair 0-hit in
every slice's exact_exprs, the registry has 0
`source_map_rules_with_rules_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
Map.rules(Rules). The other methods of the bundle have their
own register scripts and merge into the SAME
N2803 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/Map.java'
PROOF = '/root/C08MapRulesWithRulesProof'
OWNER = 'SourceMapState.source_map_rules_with_rules_state'
TESTS = ['test_c08_map_rules_with_rules_registration', 'test_all_c08_map_rules_with_rules_input_evidence_is_exact', 'test_map_rules_with_rules_state', 'test_reference_graph_and_actual_c08_map_rules_with_rules']
SLICE_SOURCES = [
    'core/src/mindustry/maps/Map.java',
]
EXACT_EXPRS = ['    public Rules rules(Rules base){', '            Rules result = JsonIO.read(Rules.class, base, tags.get("rules", "{}").replace("teams:{2:{infiniteAmmo:true}},", ""));', '            if(result.planet == Planets.serpulo && result.hasEnv(Env.scorching)){', '                result.planet = Planets.erekir;', '            if(result.planet == null) result.planet = Planets.serpulo;', '            if(result.spawns.isEmpty()) result.spawns = Vars.waves.get();', '            return new Rules();']
JAVA_METHOD = 'Map.rules(Rules)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Map.rules(Rules) Windows Godot proof -- debt in GOAL.md section 5: the N2803 proof runs headless on Linux here and waits for a Windows Godot run.', 'Map.rules(Rules) is CLEAN, verified FREE-check 6 steps at HEAD ad330384 (2026-12-16): java_method exact 0-hit (whitespace-normalized, `(` terminator; prefix hits are other overloads N2763/N2784), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_map_rules_with_rules_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: JsonIO callee-result descriptor (F2 body not ported); tags hack replacement verbatim in GD, serpulo+scorching to erekir, null planet to serpulo, empty spawns to waves callee result, read failure logs and returns fresh Rules. MAIN THREAD XÁC NHẬN conditional file-descriptor frame khi cấp số 2026-12-16 (tiền lệ N2723/N2790/N2793); Map.rules(Rules) F2-adjacent ĐƯỢC XÁC NHẬN RIÊNG: JsonIO chỉ callee-result + tags hack mô hình descriptor, KHÔNG port thân F2 (cùng hình dạng readMeta N2797/writeRules N2796) -- recorded here and in deferred. (research C8-39 SLOT-B8)', 'Canonical-only slice: maps/ has no /type/ segment, so nothing mirrors into the type JSONs.', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2803 bundle (Maps.load(), Maps.saveMap(ObjectMap<String, String>, boolean), Maps.importMap(Fi), Maps.loadPreviews(), Maps.createNewPreview(Map, Cons<Exception>), Map.rules(Rules)) have their own register scripts and merge into the SAME N2803 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; '); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- SourceMapState.gd in Java order (rules_with_rules after rules() 97, before filters 121). Canonical-only: maps/ has no /type/, no mirror.', 'JsonIO.read body is F2 frame-blocked and only its callee result is modeled; the tags hack replacement itself runs verbatim in GD.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'tags': a('Dictionary', '            Rules result = JsonIO.read(Rules.class, base, tags.get("rules", "{}").replace("teams:{2:{infiniteAmmo:true}},", ""));', 'The map tags; rules defaults to the empty object string.'),
        'base': a('Dictionary', '    public Rules rules(Rules base){', 'The base Rules descriptor passed to JsonIO.read.'),
        'parsed': a('Variant', '            Rules result = JsonIO.read(Rules.class, base, tags.get("rules", "{}").replace("teams:{2:{infiniteAmmo:true}},", ""));', 'The JsonIO.read callee-result Rules descriptor (F2 body NOT ported).'),
        'read_throws': a('bool', '            return new Rules();', 'Whether JsonIO.read throws.'),
        'error': a('String', '            return new Rules();', 'The caught exception descriptor.'),
        'waves_result': a('Array', '            if(result.spawns.isEmpty()) result.spawns = Vars.waves.get();', 'The Vars.waves.get() callee result for empty spawns.'),
    }
    method_outputs = {
        'rules': a('Dictionary', '            return new Rules();', 'The resulting Rules descriptor, fresh on catch.'),
        'replaced_string': a('String', '            Rules result = JsonIO.read(Rules.class, base, tags.get("rules", "{}").replace("teams:{2:{infiniteAmmo:true}},", ""));', 'The tags string after the hack replacement.'),
        'ops': a('Array', '            Rules result = JsonIO.read(Rules.class, base, tags.get("rules", "{}").replace("teams:{2:{infiniteAmmo:true}},", ""));', 'Descriptor ops: jsonio_read then log_err on catch.'),
        'caught': a('bool', '            return new Rules();', 'Whether the read failure was caught.'),
    }
    return method_inputs, method_outputs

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
        ('N2803', OWNER, 'source_map_rules_with_rules_state', JAVA_FILE, 'mindustry.maps.Map', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Map.rules(Rules) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Map.rules(Rules) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2803', {})
    source_symbols.upsert_source_slice(GODOT, 'N2803', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.Map'),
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
