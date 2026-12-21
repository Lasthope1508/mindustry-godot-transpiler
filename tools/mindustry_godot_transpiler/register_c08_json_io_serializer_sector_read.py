"""JsonIO.read(Json,JsonValue,Class) [json_io_serializer_sector_read] register (N2868, bundled).

One of six methods of N2868 (research C8-42 SLOT-B1, Tier B, canonical-only -- io/ has no /type/ segment, no mirror contract).
Frame F2 JsonIO-string approved by Lasthope 2026-12-21: anon Json/CustomJson override + Serializer<T> descriptor; GD recreates semantics, callee results as descriptors. Apply frame not claimed here (C1 slot).
FREE-check at HEAD c8672a2e: java_method exact/prefix/shorthand/bare 0-hit for this method (JsonIO.read(Json,JsonValue,Class) hits are N2861-N2863 other anon serializer types, dedupe in joined field), decl+body literals free in exact_exprs, registry stem and GD symbol 0-hit, planned files absent, N2868 free. No shorthand-ported GD function, no twin.
Bundled-slice note: the six N2868 methods (JsonIO.writeValue(Object,Class,Class); JsonIO.convertToString(Object); JsonIO.resolveClass(String); JsonIO.CustomJson.newInstance(Class); JsonIO.read(Json,JsonValue,Class); JsonIO.read(Json,JsonValue,Class)) have their own register scripts merging into the SAME N2868 ledger entry (combined fields joined with '; '); merge idempotent and order preserving. GD home SourceJsonIOState, Java order per function.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/JsonIO.java'
PROOF = '/root/C08JsonIOSerializerSectorReadProof'
OWNER = 'SourceJsonIOState.source_json_io_serializer_sector_read_state'
TESTS = ['test_c08_json_io_serializer_sector_read_registration', 'test_all_c08_json_io_serializer_sector_read_input_evidence_is_exact', 'test_json_io_serializer_sector_read_state', 'test_reference_graph_and_actual_c08_json_io_serializer_sector_read']
SLICE_SOURCES = ['core/src/mindustry/io/JsonIO.java']
EXACT_EXPRS = ['            public Sector read(Json json, JsonValue jsonData, Class type){', '                String name = jsonData.asString();', "                int idx = name.lastIndexOf('-');", '                return Vars.content.<Planet>getByName(ContentType.planet, name.substring(0, idx)).sectors.get(Integer.parseInt(name.substring(idx + 1)));']
JAVA_METHOD = 'JsonIO.read(Json,JsonValue,Class)'
JAVA_CLASS = 'mindustry.io.JsonIO'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['JsonIO.read(Json,JsonValue,Class) [json_io_serializer_sector_read] Windows Godot proof -- debt in GOAL.md section 5: the N2868 proof runs headless on Linux here and waits for a Windows Godot run.', 'Frame F2 JsonIO-string approved by Lasthope 2026-12-21 (research C8-42 SLOT-B1): anon Json/CustomJson override and Serializer<T> descriptor in JsonIO.apply; GD recreates semantics, callee results are descriptors; apply frame itself belongs to C1 slot.', 'Bundled-slice note: six N2868 methods merge into one ledger entry; each method has its own register/test/proof. Canonical-only: no mirror contract. Shared java_method JsonIO.read(Json,JsonValue,Class) appears once in joined field; stems/owners distinguish the two anon read serializers (Color/Sector), as in N2862.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'as_string': a('Variant', '                String name = jsonData.asString();', 'Sector name string; null NPEs on lastIndexOf.'),
        'planet_result': a('Variant', '                return Vars.content.<Planet>getByName(ContentType.planet, name.substring(0, idx)).sectors.get(Integer.parseInt(name.substring(idx + 1)));', 'getByName planet result; null NPEs before parseInt.'),
        'sectors_size': a('int', '                return Vars.content.<Planet>getByName(ContentType.planet, name.substring(0, idx)).sectors.get(Integer.parseInt(name.substring(idx + 1)));', 'sectors Seq size for get bounds.'),
        'sector_result': a('Variant', '                return Vars.content.<Planet>getByName(ContentType.planet, name.substring(0, idx)).sectors.get(Integer.parseInt(name.substring(idx + 1)));', 'sectors.get callee result.'),
        'type': a('Variant', '            public Sector read(Json json, JsonValue jsonData, Class type){', 'type unused.'),
    }
    method_outputs = {
        'ops': a('Array', '                String name = jsonData.asString();', 'Ordered lookup ops up to throw point.'),
        'result': a('Variant', '                return Vars.content.<Planet>getByName(ContentType.planet, name.substring(0, idx)).sectors.get(Integer.parseInt(name.substring(idx + 1)));', 'Sector descriptor or null on throw.'),
        'planet_name': a('Variant', '                return Vars.content.<Planet>getByName(ContentType.planet, name.substring(0, idx)).sectors.get(Integer.parseInt(name.substring(idx + 1)));', 'Substring before last dash.'),
        'sector_id': a('Variant', '                return Vars.content.<Planet>getByName(ContentType.planet, name.substring(0, idx)).sectors.get(Integer.parseInt(name.substring(idx + 1)));', 'Parsed id or null before parse.'),
        'error': a('String', '                String name = jsonData.asString();', 'NPE/StringIndexOutOfBounds/NumberFormat/IndexOutOfBounds legs.'),
        'completed': a('bool', '                String name = jsonData.asString();', 'True only on successful get.'),
        'parse_evaluated': a('bool', '                return Vars.content.<Planet>getByName(ContentType.planet, name.substring(0, idx)).sectors.get(Integer.parseInt(name.substring(idx + 1)));', 'Receiver planet evaluated before parseInt argument.'),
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
        ('N2868', OWNER, 'source_json_io_serializer_sector_read_state', JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed JsonIO.read(Json,JsonValue,Class) [json_io_serializer_sector_read] state from JsonIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed JsonIO.read(Json,JsonValue,Class) [json_io_serializer_sector_read] state from JsonIO.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2868', {})
    source_symbols.upsert_source_slice(GODOT, 'N2868', dict(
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
