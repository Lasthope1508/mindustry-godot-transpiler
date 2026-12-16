"""ContentParser.readValue(Class<T>,Class,JsonValue,Class) register (N2822, bundled).

ContentParser.readValue(Class<T>,Class,JsonValue,Class) (core/src/mindustry/mod/ContentParser.java:430-439) is one of the five bundled methods of N2822 (batch C8-69, research C8-40 SLOT-B5, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-17 (descriptor JsonValue/class-map, precedent B12 C8-39): descriptor/callee-result only, no F1-F6 body (in particular no F2 JsonIO-string body), no twin-register.
Anonymous Json parser override; internalRead is a separate Tier C slot (C8-40 SLOT-C2), only its result descriptor is consumed here.

NOT a twin-register: CLEAN verified at HEAD 38aed73e: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2822 free. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/ContentParser.java.

Bundled-slice note: this script registers ONLY ContentParser.readValue(Class<T>,Class,JsonValue,Class). The other four methods of N2822 have their own register scripts and merge into the SAME N2822 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/ContentParser.java'
PROOF = '/root/C08ContentParserReadValueProof'
OWNER = 'SourceContentParserState.source_content_parser_read_value_state'
TESTS = ['test_c08_content_parser_read_value_registration', 'test_all_c08_content_parser_read_value_input_evidence_is_exact', 'test_content_parser_read_value_state', 'test_reference_graph_and_actual_c08_content_parser_read_value']
SLICE_SOURCES = ['core/src/mindustry/mod/ContentParser.java']
EXACT_EXPRS = ['        public <T> T readValue(Class<T> type, Class elementType, JsonValue jsonData, Class keyType){', '            T t = internalRead(type, elementType, jsonData, keyType);', '            if(t != null && !Reflect.isWrapper(t.getClass()) && (type == null || !type.isPrimitive())){', '                checkNullFields(t);', '                if(jsonData.isObject()){', '                    listeners.each(hook -> hook.parsed(type, jsonData, t));', '                }', '            }', '            return t;', '        }']
JAVA_METHOD = 'ContentParser.readValue(Class<T>,Class,JsonValue,Class)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ContentParser.readValue(Class<T>,Class,JsonValue,Class) Windows Godot proof -- debt in GOAL.md section 5: the N2822 proof runs headless on Linux here and waits for a Windows Godot run.', 'ContentParser.readValue(Class<T>,Class,JsonValue,Class) is CLEAN, verified at HEAD 38aed73e: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2822 free. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-17 (descriptor JsonValue/class-map, precedent B12 C8-39): descriptor/callee-result only, no F1-F6 body (in particular no F2 JsonIO-string body), no twin-register.', 'Anonymous Json parser override; internalRead is a separate Tier C slot (C8-40 SLOT-C2), only its result descriptor is consumed here.', 'The other methods of the N2822 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY ContentParser.readValue(Class<T>,Class,JsonValue,Class).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2822.']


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
        'type_name': a('Variant', '        public <T> T readValue(Class<T> type, Class elementType, JsonValue jsonData, Class keyType){', 'Requested type by name, null allowed.'),
        'element_type_name': a('Variant', '        public <T> T readValue(Class<T> type, Class elementType, JsonValue jsonData, Class keyType){', 'Element type by name, null allowed.'),
        'key_type_name': a('Variant', '        public <T> T readValue(Class<T> type, Class elementType, JsonValue jsonData, Class keyType){', 'Key type by name, null allowed.'),
        't': a('Variant', '            T t = internalRead(type, elementType, jsonData, keyType);', 'internalRead result descriptor, callee-result, null allowed.'),
        't_is_wrapper': a('bool', '            if(t != null && !Reflect.isWrapper(t.getClass()) && (type == null || !type.isPrimitive())){', 'Reflect.isWrapper(t.getClass()) result.'),
        'type_is_primitive': a('bool', '            if(t != null && !Reflect.isWrapper(t.getClass()) && (type == null || !type.isPrimitive())){', 'type.isPrimitive() result, evaluated only for non-null type.'),
        'json_is_object': a('bool', '                if(jsonData.isObject()){', 'jsonData.isObject() result, evaluated only inside the guard.'),
    }
    method_outputs = {
        'result': a('Variant', '            return t;', 'internalRead result returned as-is, by identity.'),
        'check_null_fields': a('bool', '                checkNullFields(t);', 'True when the guard passes.'),
        'listeners_parsed': a('bool', '                    listeners.each(hook -> hook.parsed(type, jsonData, t));', 'True when guard passes and json is an object.'),
        'wrapper_checked': a('bool', '            if(t != null && !Reflect.isWrapper(t.getClass()) && (type == null || !type.isPrimitive())){', 'Short-circuit pin: wrapper test evaluated only for non-null t.'),
        'primitive_checked': a('bool', '            if(t != null && !Reflect.isWrapper(t.getClass()) && (type == null || !type.isPrimitive())){', 'Short-circuit pin: isPrimitive evaluated only for non-wrapper t and non-null type.'),
        'object_checked': a('bool', '                if(jsonData.isObject()){', 'Short-circuit pin: isObject evaluated only inside the guard.'),
        'ops': a('Array', '            T t = internalRead(type, elementType, jsonData, keyType);', 'internal_read, check_null_fields and listeners_parsed ops in Java order.'),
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
        ('N2822', OWNER, 'source_content_parser_read_value_state', JAVA_FILE, 'mindustry.mod.ContentParser', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentParser.readValue(Class<T>,Class,JsonValue,Class) state from ContentParser.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentParser.readValue(Class<T>,Class,JsonValue,Class) state from ContentParser.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2822', {})
    source_symbols.upsert_source_slice(GODOT, 'N2822', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.ContentParser'),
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
