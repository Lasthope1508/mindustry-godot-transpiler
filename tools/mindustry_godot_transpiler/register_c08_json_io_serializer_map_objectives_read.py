"""JsonIO.read(Json,JsonValue,Class) [json_io_serializer_map_objectives_read] register (N2875, bundled).

One of two methods of N2875 (research C8-42 SLOT-C2, Tier C, canonical-only -- io/ has no /type/ segment, no mirror contract).
Frame F2 JsonIO-string approved by Lasthope 2026-12-21 (research C8-42 SLOT-C2): anon Serializer<MapObjectives> descriptor in JsonIO.apply; N2874 claimed apply frame and deferred this pair to SLOT-C2. Two iterations: instantiate+editorPos+validate, then parents mapping with bounds filter; lowercase class tag returns a NEW empty MapObjectives discarding already-added objectives; missing parents node NPEs in second iteration; null readValue result NPEs at editorPos leg or validate.
FREE-check at HEAD 134107fb: java_method JsonIO.read(Json,JsonValue,Class) hits are other anon serializer types (N2862/N2863/N2868/N2869, dedupe in joined field, stems/owners distinguish), decl+body distinctive literals free in exact_exprs (generic braces/@Override owned elsewhere excluded), registry stem and GD symbol 0-hit, planned files absent, N2875 free. No shorthand-ported GD function, no twin.
Bundled-slice note: the two N2875 methods (MapObjectives serializer write/read) have their own register scripts merging into the SAME N2875 ledger entry (combined fields joined with '; '); merge idempotent and order preserving. GD home SourceJsonIOState, Java order write before read before CustomJson."""

import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/JsonIO.java'
PROOF = '/root/C08JsonIOSerializerMapObjectivesReadProof'
OWNER = 'SourceJsonIOState.source_json_io_serializer_map_objectives_read_state'
TESTS = ['test_c08_json_io_serializer_map_objectives_read_registration', 'test_all_c08_json_io_serializer_map_objectives_read_input_evidence_is_exact', 'test_json_io_serializer_map_objectives_read_state', 'test_reference_graph_and_actual_c08_json_io_serializer_map_objectives_read']
SLICE_SOURCES = ['core/src/mindustry/io/JsonIO.java']
EXACT_EXPRS = ['            public MapObjectives read(Json json, JsonValue data, Class type){', '                var exec = new MapObjectives();', '                // First iteration to instantiate the objectives.', '                for(var value = data.child; value != null; value = value.next){', '                    if(value.has("class") && Character.isLowerCase(value.getString("class").charAt(0))){', '                        return new MapObjectives();', '                    MapObjective obj = json.readValue(MapObjective.class, value);', '                    if(value.has("editorPos")){', '                        int pos = value.getInt("editorPos");', '                        obj.editorX = Point2.x(pos);', '                        obj.editorY = Point2.y(pos);', '                    exec.all.add(obj);', '                    obj.validate();', '                // Second iteration to map the parents.', '                int i = 0;', '                for(var value = data.child; value != null; value = value.next, i++){', '                    for(var parent = value.get("parents").child; parent != null; parent = parent.next){', '                        int val = parent.asInt();', '                        if(val >= 0 && val < exec.all.size){', '                            exec.all.get(i).parents.add(exec.all.get(val));', '                return exec;']
JAVA_METHOD = 'JsonIO.read(Json,JsonValue,Class)'
JAVA_CLASS = 'mindustry.io.JsonIO'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['JsonIO.read(Json,JsonValue,Class) [json_io_serializer_map_objectives_read] Windows Godot proof -- debt in GOAL.md section 5: the N2875 proof runs headless on Linux here and waits for a Windows Godot run.', 'Frame F2 JsonIO-string approved by Lasthope 2026-12-21 (research C8-42 SLOT-C2): anon Serializer<MapObjectives> descriptor; apply frame claimed N2874, this pair deferred there to SLOT-C2. Shared JsonIO.read(Json,JsonValue,Class) java_method dedupes in joined field; stems/owners/proofs distinguish (precedent N2868/N2869). Generic brace/@Override lines owned elsewhere not re-claimed.', 'Bundled-slice note: two N2875 methods merge into one ledger entry; each method has its own register/test/proof. Canonical-only: no mirror contract.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'data_present': a('bool', '                for(var value = data.child; value != null; value = value.next){', 'False derefs data.child after new MapObjectives, NPE.'),
        'values': a('Array', '                for(var value = data.child; value != null; value = value.next){', 'JsonValue child descriptors in order: class tag/read result/editorPos/parents.'),
        'type': a('Variant', '            public MapObjectives read(Json json, JsonValue data, Class type){', 'type unused.'),
    }
    method_outputs = {
        'ops': a('Array', '                return exec;', 'Ordered new/read_value/get_int/all_add/validate/parents_add ops.'),
        'result': a('Variant', '                return exec;', 'MapObjectives descriptor, empty on lowercase early return, null on throw legs.'),
        'error': a('String', '                    obj.validate();', 'Exception name on throw legs, else empty.'),
        'completed': a('bool', '                return exec;', 'False on throw legs.'),
        'early_return': a('bool', '                        return new MapObjectives();', 'True only on lowercase class-tag early return.'),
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
        ('N2875', OWNER, 'source_json_io_serializer_map_objectives_read_state', JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed JsonIO.read(Json,JsonValue,Class) [json_io_serializer_map_objectives_read] state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed JsonIO.read(Json,JsonValue,Class) [json_io_serializer_map_objectives_read] state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2875', {})
    source_symbols.upsert_source_slice(GODOT, 'N2875', dict(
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
