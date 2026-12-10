"""Register DataPatcher.resolve(Object, String, FieldData) (N2666, single).

DataPatcher.resolve(Object, String, FieldData) (DataPatcher.java:684-743) is the
single method of N2666 (batch C8-38, C8-31 SLOT-C6, Tier C, canonical-only):
    Object[] resolve(Object object, String field, @Nullable FieldData metadata) throws Exception{
        if(object == null) return null;

        if(object == root){
            ContentType ctype = nameToType.get(field);
            if(ctype == null){
                warn("Invalid content type: " + field);
                return null;
            }
            return new Object[]{Vars.content.getNamesBy(ctype), new FieldData(ObjectMap.class, MappableContent.class, String.class)};
        }else if(object instanceof Seq<?> || object.getClass().isArray()){
            int i = Strings.parseInt(field);
            int length = object instanceof Seq s ? s.size : Array.getLength(object);

            if(i == Integer.MIN_VALUE){
                warn("Invalid number for array access: '@'", field);
                return null;
            }else if(i < 0 || i >= length){
                warn("Number outside of array bounds: '" + field + "' (length is " + length + ")");
                return null;
            }

            Object prev = object instanceof Seq s ? s.get(i) : Array.get(object, i);
            reset(() -> {
                if(object instanceof Seq seq){
                    seq.set(i, prev);
                }else{
                    Array.set(object, i, prev);
                }
            });

            return new Object[]{prev, metadata != null ? new FieldData(object instanceof Seq<?> ? metadata.elementType : metadata.type.getComponentType(), null, null) : null};
        }else if(object instanceof ObjectMap map){
            Object key = convertKeyType(field, metadata.keyType);
            if(key == null){
                warn("Null key: '@'", field);
                return null;
            }
            Object mapValue = map.get(key);
            if(mapValue == null){
                warn("No key found: '@'", field);
                return null;
            }
            return new Object[]{mapValue, null};
        }else{
            Class<?> actualType = object.getClass();
            if(actualType.isAnonymousClass()) actualType = actualType.getSuperclass();

            var fields = parser.getJson().getFields(actualType);
            var fdata = fields.get(field);
            if(fdata != null){
                if(checkField(fdata.field)) return null;

                return new Object[]{fdata.field.get(object), new FieldData(fdata)};
            }else{
                warn("Unknown field: '@' for '@'", field, actualType.getName());
                return null;
            }
        }
    }
on `public class DataPatcher` (DataPatcher.java:32). Frame (C8-31 SLOT-C6):
the object kind arrives precomputed as `object_kind` ("null" / "root" /
"seq" / "array" / "map" / "object") and every live lookup arrives
precomputed with it (content type + names, parsed index + length + prev
value, converted key + map value, field data + checkField result); the
metadata FieldData arrives folded into `seq_field_data` (null exactly
when metadata is null) and into `converted_key` (convertKeyType is F2,
not ported here). GD only runs the branch decisions, formats the
warn() lines into a warnings list, and describes the reset() callback
as a reset descriptor. GD home: SourceDataPatcherState.gd
(canonical-only -- DataPatcher.java is in mod/, its java_source has
no "/type/", so nothing mirrors into the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 04c2f471 (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, "(" terminator), the
decl+body lines are 0-hit in ledger exact_exprs
(all 28 EXACT_EXPRS below verified 0-hit before
this slice; the class line `public class
DataPatcher{` is decl-share with N2631/N2651/
N2659, not a body twin), the registry has 0
`source_data_patcher_resolve_state` symbols and
the GD symbol is 0-hit before this slice.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/DataPatcher.java'
PROOF = '/root/C08DataPatcherResolveProof'
OWNER = 'SourceDataPatcherState.source_data_patcher_resolve_state'
TESTS = [
    'test_c08_data_patcher_resolve_registration',
    'test_all_c08_data_patcher_resolve_input_evidence_is_exact',
    'test_data_patcher_resolve_state',
    'test_reference_graph_and_actual_c08_data_patcher_resolve',
]
# The slice sources the N2666 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/mod/DataPatcher.java',
]
EXACT_EXPRS = [
    '    Object[] resolve(Object object, String field, @Nullable FieldData metadata) throws Exception{',
    '        if(object == null) return null;',
    '        if(object == root){',
    '                warn("Invalid content type: " + field);',
    '            return new Object[]{Vars.content.getNamesBy(ctype), new FieldData(ObjectMap.class, MappableContent.class, String.class)};',
    '        }else if(object instanceof Seq<?> || object.getClass().isArray()){',
    '            int i = Strings.parseInt(field);',
    '            if(i == Integer.MIN_VALUE){',
    '                warn("Invalid number for array access: \'@\'", field);',
    '            }else if(i < 0 || i >= length){',
    '                warn("Number outside of array bounds: \'" + field + "\' (length is " + length + ")");',
    '            return new Object[]{prev, metadata != null ? new FieldData(object instanceof Seq<?> ? metadata.elementType : metadata.type.getComponentType(), null, null) : null};',
    '        }else if(object instanceof ObjectMap map){',
    '            Object key = convertKeyType(field, metadata.keyType);',
    '            if(key == null){',
    '                warn("Null key: \'@\'", field);',
    '            Object mapValue = map.get(key);',
    '            if(mapValue == null){',
    '                warn("No key found: \'@\'", field);',
    '            return new Object[]{mapValue, null};',
    '            var fields = parser.getJson().getFields(actualType);',
    '            var fdata = fields.get(field);',
    '                if(checkField(fdata.field)) return null;',
    '                return new Object[]{fdata.field.get(object), new FieldData(fdata)};',
    '                warn("Unknown field: \'@\' for \'@\'", field, actualType.getName());',
    '            reset(() -> {',
    '                    seq.set(i, prev);',
    'public class DataPatcher{',
]
JAVA_METHOD = 'DataPatcher.resolve(Object, String, FieldData)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 8 entries.
DEFERRED = [
    'DataPatcher.resolve(Object, String, FieldData) Windows Godot proof -- debt in GOAL.md section 5: the N2666 proof runs headless on Linux here and waits for a Windows Godot run.',
    'DataPatcher.resolve(Object, String, FieldData) is CLEAN, verified by the main thread (2026-12-10, HEAD 04c2f471): java_method 0-hit (whitespace-normalized, "(" terminator), the decl+body lines are 0-hit in ledger exact_exprs (all 28 EXACT_EXPRS verified 0-hit before this slice; the class line `public class DataPatcher{` is decl-share with N2631/N2651/N2659, not a body twin), the registry has 0 `source_data_patcher_resolve_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-31 SLOT-C6): the frame supplies `object_kind` ("null" / "root" / "seq" / "array" / "map" / "object", DataPatcher.java:685-716) plus the precomputed live lookups per leg -- content_type + content_names for the root leg (nameToType.get(field), Vars.content.getNamesBy(ctype), DataPatcher.java:688-693), index + length + prev_value + is_seq for the Seq/array leg (Strings.parseInt(field), Seq.size / Array.getLength, Seq.get / Array.get, DataPatcher.java:695-700), converted_key + map_value for the ObjectMap leg (convertKeyType(field, metadata.keyType), map.get(key), DataPatcher.java:717-722), field_data + field_cannot_edit + actual_type_name for the reflection leg (parser.getJson().getFields(actualType).get(field), checkField(fdata.field), actualType.getName(), DataPatcher.java:730-739). The metadata FieldData arrives folded into `seq_field_data` (null exactly when metadata is null, DataPatcher.java:715) and into `converted_key` (convertKeyType is F2, not ported here). The live Object, root, Seq, ObjectMap and reflected Field are never carried into the frame.',
    'Warn modeling: every warn() on the resolve path formats into the `warnings` list (Strings.format "@" substitution, DataPatcher.java:690/699/702/719/724/739); the "Field \'@\' cannot be edited." line is the checkField callee\'s warn as observed through resolve (DataPatcher.java:735 calls checkField, whose own N2651 slice models only the boolean -- this slice models the warning text in the resolve envelope because resolve\'s contract surfaces all warnings emitted along its path).',
    'Reset descriptor: the reset() callback registered in the Seq/array leg (DataPatcher.java:704-712) is described as `reset` {index, prev_value, is_seq} for the frame to apply; the live `resetters` list itself is patcher state and is not modeled here.',
    'TRAP (parseInt sentinel): arc Strings.parseInt(String) returns Integer.MIN_VALUE when the field is not a number (Strings.java:661-663, parseInt(s, Integer.MIN_VALUE)) -- the frame hands the parsed index with that sentinel, and GD compares against -2147483648 (GD int is 64-bit, the literal fits).',
    'Branch order: Java evaluates null -> root -> Seq/array -> ObjectMap -> reflection (DataPatcher.java:685-730) and GD mirrors the same order; an unknown object_kind falls through to the reflection leg, exactly as the Java final else does.',
    'Reference vectors (cross-checked 2026-12-10 against an independent Python implementation of the same Java algorithm): null object -> (null, [], null); root + valid type "item" -> ([copper, lead], FieldData{ObjectMap, MappableContent, String}); root + unknown type -> (null, ["Invalid content type: nope"]); Seq index 1/3 -> ("B", FieldData{String}, reset{1, "B", true}); Seq field "abc" -> (null, ["Invalid number for array access: \'abc\'"]); Seq index 5/3 -> (null, ["Number outside of array bounds: \'5\' (length is 3)"]); map hit -> (42, null); map missing -> (null, ["No key found: \'key2\'"]); map null key -> (null, ["Null key: \'key3\'"]); field hit -> (7, FieldData{int}); field unknown -> (null, ["Unknown field: \'zzz\' for \'mindustry.SomeClass\'"]); field @NoPatch -> (null, ["Field \'speed\' cannot be edited."]).',
]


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
        'field': a('String', '    Object[] resolve(Object object, String field, @Nullable FieldData metadata) throws Exception{', 'The patch path segment to resolve (DataPatcher.java:684): a content-type name on the root leg, an index on the Seq/array leg, a map key string on the ObjectMap leg, or a field name on the reflection leg.'),
        'object_kind': a('String', '        if(object == null) return null;', 'Which runtime kind the object is (DataPatcher.java:685-716 + final else): "null" when object is null, "root" for the static root object, "seq" / "array" for Seq / Java arrays, "map" for ObjectMap, "object" for the reflection leg.'),
        'content_type': a('String', '            ContentType ctype = nameToType.get(field);', 'The content type for the field on the root leg (DataPatcher.java:688, nameToType.get(field)): the type name string, or null when the field names no known content type.'),
        'content_names': a('Array', '            return new Object[]{Vars.content.getNamesBy(ctype), new FieldData(ObjectMap.class, MappableContent.class, String.class)};', 'The content names for the type on the root leg (DataPatcher.java:693, Vars.content.getNamesBy(ctype)): an Array of content name strings.'),
        'index': a('int', '            int i = Strings.parseInt(field);', 'The parsed index on the Seq/array leg (DataPatcher.java:695, Strings.parseInt(field)): arc Strings.parseInt returns Integer.MIN_VALUE (-2147483648) when the field is not a number.'),
        'length': a('int', '            int length = object instanceof Seq s ? s.size : Array.getLength(object);', 'The sequence length on the Seq/array leg (DataPatcher.java:696): Seq.size or Array.getLength(object).'),
        'prev_value': a('Variant', '            Object prev = object instanceof Seq s ? s.get(i) : Array.get(object, i);', 'The element at the index on the Seq/array leg (DataPatcher.java:700): Seq.get(i) or Array.get(object, i).'),
        'is_seq': a('bool', '        }else if(object instanceof Seq<?> || object.getClass().isArray()){', 'Whether the object is a Seq (true) or a Java array (false) on the Seq/array leg (DataPatcher.java:694): selects the Seq.set branch of the reset callback.'),
        'seq_field_data': a('Dictionary', '            return new Object[]{prev, metadata != null ? new FieldData(object instanceof Seq<?> ? metadata.elementType : metadata.type.getComponentType(), null, null) : null};', 'The FieldData returned on the Seq/array leg (DataPatcher.java:715): {type_name, element_type_name, key_type_name}, precomputed from metadata (elementType for a Seq, the component type for an array) -- null exactly when metadata is null.'),
        'converted_key': a('Variant', '            Object key = convertKeyType(field, metadata.keyType);', 'The converted map key on the ObjectMap leg (DataPatcher.java:717, convertKeyType(field, metadata.keyType)): convertKeyType is F2, not ported here, so the key arrives precomputed; null when conversion yields no key.'),
        'map_value': a('Variant', '            Object mapValue = map.get(key);', 'The map value for the converted key on the ObjectMap leg (DataPatcher.java:722, map.get(key)): null when the key is absent (Java warns "No key found" for a null value, whether absent or null-valued).'),
        'field_data': a('Dictionary', '            var fdata = fields.get(field);', 'The field metadata on the reflection leg (DataPatcher.java:733, parser.getJson().getFields(actualType).get(field)): {field_value, type_name, element_type_name, key_type_name}, precomputed -- null when the type has no such field.'),
        'field_cannot_edit': a('bool', '                if(checkField(fdata.field)) return null;', 'The checkField result on the reflection leg (DataPatcher.java:735, checkField(fdata.field), ported in N2651): true when the field or its declaring class carries @NoPatch.'),
        'actual_type_name': a('String', '                warn("Unknown field: \'@\' for \'@\'", field, actualType.getName());', 'The runtime type name on the reflection leg (DataPatcher.java:739, actualType.getName()): used only in the "Unknown field" warning.'),
    }
    method_outputs = {
        'result': a('Array', '            return new Object[]{mapValue, null};', 'The resolved pair (DataPatcher.java:693/715/727/737): an Array [value, FieldData dict] -- the FieldData dict is {type_name, element_type_name, key_type_name}, or null on the ObjectMap leg -- or null when resolution fails (with the failure in warnings).'),
        'warnings': a('Array', '                warn("Invalid content type: " + field);', 'The formatted warn() lines emitted along the resolve path (DataPatcher.java:690/699/702/719/724/739): an Array of Strings, empty on success.'),
        'reset': a('Dictionary', '            reset(() -> {', 'The reset() callback registered on the Seq/array leg (DataPatcher.java:704-712): a descriptor {index, prev_value, is_seq} for the frame to restore the previous element -- null on every other leg.'),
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
        ('N2666', OWNER, 'source_data_patcher_resolve_state', JAVA_FILE, 'mindustry.mod.DataPatcher', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed DataPatcher.resolve(Object, String, FieldData) state from core/src/mindustry/mod/DataPatcher.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed DataPatcher.resolve(Object, String, FieldData) state from core/src/mindustry/mod/DataPatcher.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2666', {})
    source_symbols.upsert_source_slice(GODOT, 'N2666', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.mod.DataPatcher'),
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
