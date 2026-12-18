"""DataPatcher.assign(Object,String,Object,FieldData,Object,String) register (N2853).

DataPatcher.assign (core/src/mindustry/mod/DataPatcher.java:379-631) is C8-41 SLOT-C3 part 1 (Tier C, split one method per slice, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-18 (descriptor JsonValue/file, precedent N2851/N2852): descriptor/callee-result only, no F1-F6 body, no twin-register.
Object/value/metadata arrive as descriptors; resolve/visit/assignValue/modifiedField/reset/convertKeyType/checkField/readBlockConsumers legs are emitted as ops in Java order, not executed against live content.

NOT a twin-register: CLEAN verified at HEAD 6613d6e8: java_method prefix DataPatcher.assign( 0-hit (only sibling assignValue owned by N2809), decl and distinctive body literals 0-hit in ledger exact_exprs (generic brace/try/finally lines already owned elsewhere are not re-claimed), registry stem and GD symbol 0-hit, N2853 free. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/DataPatcher.java.
CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/DataPatcher.java'
PROOF = '/root/C08DataPatcherAssignProof'
OWNER = 'SourceDataPatcherState.source_data_patcher_assign_state'
TESTS = ['test_c08_data_patcher_assign_registration', 'test_all_c08_data_patcher_assign_input_evidence_is_exact', 'test_data_patcher_assign_state', 'test_reference_graph_and_actual_c08_data_patcher_assign']
SLICE_SOURCES = ['core/src/mindustry/mod/DataPatcher.java']
EXACT_EXPRS = ['    void assign(Object object, String field, Object value, @Nullable FieldData metadata, @Nullable Object parentObject, @Nullable String parentField) throws Exception{', '        if(field == null || field.isEmpty()) return;', '        int oldLength = visitStack.size;', '            //field.field2.field3 nested syntax', "            if(field.indexOf('.') != -1){", '                //resolve the field chain until the final field is reached', '                String[] path = field.split("\\\\.");', '                for(int i = 0; i < path.length - 1; i++){', '                    parentObject = object;', '                    parentField = path[i];', '                    Object[] result = resolve(object, path[i], metadata);', '                    if(result == null){', '                        warn("Failed to resolve @.@", object, path[i]);', '                        return;', '                    object = result[0];', '                    metadata = (FieldData)result[1];', '                    if(i < path.length - 2){', '                        visit(object);', '                field = path[path.length - 1];', '            visit(object);', '            if(object == root){', '                if(value instanceof JsonValue jval && jval.isObject()){', '                    for(var child : jval){', '                        assign(root, field + "." + child.name, child, null, null, null);', '                    warn("Content \'@\' cannot be assigned.", field);', '            }else if(object instanceof Seq<?> || object.getClass().isArray()){', '                if(field.equals("+")){', '                    var meta = new FieldData(metadata.type.isArray() ? metadata.type.getComponentType() : metadata.elementType, null, null);', '                    boolean multiAdd;', '                    if(value instanceof JsonValue jval && jval.isArray()){', '                        meta = metadata;', '                        multiAdd = true;', '                        multiAdd = false;', '                    //handle array addition syntax', '                    if(object instanceof Seq s){', '                        modifiedField(parentObject, parentField, s.copy());', '                        assignValue(object, field, meta, () -> null, val -> {', '                            if(multiAdd){', '                                s.addAll((Seq)val);', '                            }else{', '                                s.add(val);', '                        }, value, false);', '                        modifiedField(parentObject, parentField, copyArray(object));', '                        var fobj = object;', '                        var fpo = parentObject;', '                        var fpf = parentField;', '                        assignValue(parentObject, parentField, meta, () -> null, val -> {', '                            try{', "                                //create copy array, put the new object in the last slot, and assign the parent's field to it", '                                int len = Array.getLength(fobj);', '                                Object copy;', '                                if(multiAdd){', '                                    int otherLen = Array.getLength(val);', '                                    copy = Array.newInstance(fobj.getClass().getComponentType(), len + otherLen);', '                                    System.arraycopy(val, 0, copy, len, otherLen);', '                                    System.arraycopy(fobj, 0, copy, 0, len);', '                                }else{', '                                    copy = Array.newInstance(fobj.getClass().getComponentType(), len + 1);', '                                    Array.set(copy, len, val);', '                                }', '                                assign(fpo, fpf, copy, null, null, null);', '                            }catch(Exception e){', '                                throw new RuntimeException(e);', '                    if(metadata != null){', '                        var meta = new FieldData(metadata.type.isArray() ? metadata.type.getComponentType() : metadata.elementType, null, null);', '                        if(meta.type != null){', '                            metadata = meta;', '                    int i = Strings.parseInt(field);', '                    int length = object instanceof Seq s ? s.size : Array.getLength(object);', '                    if(i == Integer.MIN_VALUE){', '                        warn("Invalid number for array access: \'@\'", field);', '                    }else if(i < 0 || i >= length){', '                        warn("Number outside of array bounds: \'" + field + "\' (length is " + length + ")");', '                        assignValue(object, field, metadata, () -> s.get(i), val -> s.set(i, val), value, true);', '                        assignValue(object, field, metadata, () -> Array.get(fobj, i), val -> Array.set(fobj, i, val), value, true);', '            }else if(object instanceof ObjectSet set && field.equals("+")){', '                modifiedField(parentObject, parentField, set.copy());', '                var meta = new FieldData(metadata.elementType, null, null);', '                boolean multiAdd;', '                if(value instanceof JsonValue jval && jval.isArray()){', '                    meta = metadata;', '                    multiAdd = true;', '                    multiAdd = false;', '                assignValue(object, field, multiAdd ? meta : metadata, () -> null, val -> {', '                    if(multiAdd){', '                        set.addAll((ObjectSet)val);', '                        set.add(val);', '                }, value, false);', '            }else if(object instanceof ObjectMap map){', '                if(metadata == null){', '                    warn("ObjectMap cannot be parsed without metadata: @.@", parentObject, parentField);', '                    return;', '                Object key = convertKeyType(field, metadata.keyType);', '                if(key == null){', '                    warn("Null key: \'@\'", field);', '                var copy = map.copy();', '                reset(() -> map.set(copy));', '                if(value instanceof JsonValue jval && jval.isString() && (jval.asString().equals("-"))){', '                    //removal syntax:', '                    //"value": "-"', '                    map.remove(key);', '                    assignValue(object, field, new FieldData(metadata.elementType, null, null), () -> map.get(key), val -> map.put(key, val), value, false);', '            }else if(object instanceof ObjectFloatMap map){', '                    warn("ObjectFloatMap cannot be parsed without metadata: @.@", parentObject, parentField);', '                Object key = convertKeyType(field, metadata.elementType);', '                    map.remove(key, 0f);', '                    assignValue(object, field, new FieldData(float.class, null, null), () -> map.get(key, 0f), val -> map.put(key, (Float)val), value, false);', '            }else if(object instanceof Attributes map && value instanceof JsonValue jval){', '                Attribute key = Attribute.getOrNull(field);', '                    warn("Unknown attribute: \'@\'", field);', '                if(!jval.isNumber()){', '                    warn("Attribute value must be a number: \'@\'", jval);', '                float prev = map.get(key);', '                reset(() -> map.set(key, prev));', '                map.set(key, jval.asFloat());', '                Class<?> actualType = object.getClass();', '                if(actualType.isAnonymousClass()) actualType = actualType.getSuperclass();', '                var fields = parser.getJson().getFields(actualType);', '                var fdata = fields.get(field);', '                var fobj = object;', '                if(value instanceof JsonValue jsv && object instanceof UnitType && field.equals("controller")){', '                    var fmeta = fields.get("controller");', '                    assignValue(object, "controller", new FieldData(fmeta), () -> Reflect.get(fobj, fmeta.field), val -> Reflect.set(fobj, fmeta.field, val), (Func<Unit, UnitController>)(u -> parser.resolveController(jsv.asString()).get()), true);', '                }else if(value instanceof JsonValue jsv && object instanceof UnitType && field.equals("aiController")){', '                    var fmeta = fields.get("aiController");', '                    assignValue(object, "aiController", new FieldData(fmeta), () -> Reflect.get(fobj, fmeta.field), val -> Reflect.set(fobj, fmeta.field, val), parser.resolveController(jsv.asString()), true);', '                }else if(fdata != null){', '                    if(checkField(fdata.field)) return;', '                    assignValue(object, field, new FieldData(fdata), () -> Reflect.get(fobj, fdata.field), fv -> {', '                        if(fv == null && !fdata.field.isAnnotationPresent(Nullable.class) && !(Vars.headless && ContentParser.implicitNullable.contains(fdata.field.getType()))){', '                            warn("Field \'@\' cannot be null.", fdata.field);', '                        Reflect.set(fobj, fdata.field, fv);', '                    }, value, true);', '                }else if(value instanceof JsonValue jsv && object instanceof Block bl && jsv.isObject() && field.equals("consumes")){', '                    Seq<Consume> prevBuilder = Reflect.<Seq<Consume>>get(Block.class, bl, "consumeBuilder").copy();', '                    boolean hadItems = bl.hasItems, hadLiquids = bl.hasLiquids, hadPower = bl.hasPower, acceptedItems = bl.acceptsItems;', '                    Runnable resetCons = () -> {', '                        Reflect.set(Block.class, bl, "consumeBuilder", prevBuilder);', '                        bl.reinitializeConsumers();', '                        bl.hasItems = hadItems;', '                        bl.hasLiquids = hadLiquids;', '                        bl.hasPower = hadPower;', '                        bl.acceptsItems = acceptedItems;', '                    };', '                    reset(resetCons);', "                        bl.hasPower = false; //if a block doesn't have a power consumer, hasPower should be false. if it does, it will get set to true in reinitializeConsumers", '                        parser.readBlockConsumers(bl, jsv);', '                    }catch(Throwable e){', '                        resetCons.run();', '                        warn("Failed to read consumers for \'@\': @", bl, Strings.getSimpleMessage(e));', '                }else if(value instanceof JsonValue jsv && object instanceof UnitType && field.equals("type")){', '                    var fmeta = fields.get("constructor");', '                    assignValue(object, "constructor", new FieldData(fmeta), () -> Reflect.get(fobj, fmeta.field), val -> Reflect.set(fobj, fmeta.field, val), parser.unitType(jsv), true);', '                    warn("Unknown field \'@\' for class \'@\'", field, actualType.getSimpleName());', '            visitStack.truncate(oldLength);']
JAVA_METHOD = 'DataPatcher.assign(Object,String,Object,FieldData,Object,String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['DataPatcher.assign(Object,String,Object,FieldData,Object,String) Windows Godot proof -- debt in GOAL.md section 5: the N2853 proof runs headless on Linux here and waits for a Windows Godot run.', 'DataPatcher.assign is CLEAN, verified at HEAD 6613d6e8: java_method prefix 0-hit (sibling assignValue owned by N2809), decl and distinctive body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2853 free. No twin-register needed; generic brace/try/finally lines owned by other slices are not re-claimed.', 'Frame confirmed by main thread at numbering 2026-12-18 (descriptor JsonValue/file, precedent N2851/N2852): descriptor/callee-result only, no F1-F6 body, no twin-register.', 'Object/value/metadata are descriptors; resolve/visit/assignValue/modifiedField/reset/convertKeyType/checkField/readBlockConsumers legs are ops in Java order, not executed against live content. The array-append lambda exception wrap (RuntimeException) is modeled in lambda ops only.', 'CANONICAL-ONLY slice (no java_source under /type/): no mirror contract is created in the type JSONs for N2853.']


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
        'object_kind': a('String', '            }else if(object instanceof Seq<?> || object.getClass().isArray()){', 'Object branch kind: root/seq/array/object_set/object_map/object_float_map/attributes/unit_type/block/other.'),
        'object_name': a('String', '            visit(object);', 'Object descriptor token (toString form).'),
        'field': a('Variant', '        if(field == null || field.isEmpty()) return;', 'Field name, null allowed.'),
        'value': a('Dictionary', '                if(value instanceof JsonValue jval && jval.isObject()){', 'Value descriptor {kind, text, children, number}.'),
        'metadata': a('Variant', '    void assign(Object object, String field, Object value, @Nullable FieldData metadata, @Nullable Object parentObject, @Nullable String parentField) throws Exception{', 'FieldData descriptor or null.'),
        'parent_object': a('Variant', '    void assign(Object object, String field, Object value, @Nullable FieldData metadata, @Nullable Object parentObject, @Nullable String parentField) throws Exception{', 'Parent object token, null allowed.'),
        'parent_field': a('Variant', '    void assign(Object object, String field, Object value, @Nullable FieldData metadata, @Nullable Object parentObject, @Nullable String parentField) throws Exception{', 'Parent field name, null allowed.'),
        'visit_stack_size': a('int', '        int oldLength = visitStack.size;', 'visitStack.size before the try.'),
        'nested_steps': a('Array', '                    Object[] result = resolve(object, path[i], metadata);', 'Resolve results for nested path legs in Java order.'),
        'length': a('int', '                    int length = object instanceof Seq s ? s.size : Array.getLength(object);', 'Seq size or array length of the final object.'),
        'other_length': a('int', '                                    int otherLen = Array.getLength(val);', 'Length of the multi-add array value.'),
        'converted_key': a('Variant', '                Object key = convertKeyType(field, metadata.keyType);', 'convertKeyType callee-result, null allowed.'),
        'attribute_key': a('Variant', '                Attribute key = Attribute.getOrNull(field);', 'Attribute.getOrNull result, null when unknown.'),
        'attribute_prev': a('float', '                float prev = map.get(key);', 'Previous attribute value.'),
        'actual_type_simple_name': a('String', '                Class<?> actualType = object.getClass();', 'object.getClass().getSimpleName().'),
        'actual_is_anonymous': a('bool', '                if(actualType.isAnonymousClass()) actualType = actualType.getSuperclass();', 'actualType.isAnonymousClass() result.'),
        'superclass_simple_name': a('String', '                if(actualType.isAnonymousClass()) actualType = actualType.getSuperclass();', 'Superclass simple name for anonymous classes.'),
        'fields': a('Dictionary', '                var fields = parser.getJson().getFields(actualType);', 'Field metadata descriptors by field name.'),
        'check_field_result': a('bool', '                    if(checkField(fdata.field)) return;', 'checkField callee-result.'),
        'headless': a('bool', '                        if(fv == null && !fdata.field.isAnnotationPresent(Nullable.class) && !(Vars.headless && ContentParser.implicitNullable.contains(fdata.field.getType()))){', 'Vars.headless flag.'),
        'implicit_nullable_contains': a('bool', '                        if(fv == null && !fdata.field.isAnnotationPresent(Nullable.class) && !(Vars.headless && ContentParser.implicitNullable.contains(fdata.field.getType()))){', 'ContentParser.implicitNullable.contains(field type) result.'),
        'consumes': a('Dictionary', '                    Seq<Consume> prevBuilder = Reflect.<Seq<Consume>>get(Block.class, bl, "consumeBuilder").copy();', 'Consume-builder snapshot and readBlockConsumers outcome descriptor.'),
        'resolve_controller_result': a('Variant', '                    assignValue(object, "aiController", new FieldData(fmeta), () -> Reflect.get(fobj, fmeta.field), val -> Reflect.set(fobj, fmeta.field, val), parser.resolveController(jsv.asString()), true);', 'parser.resolveController callee-result.'),
        'unit_type_result': a('Variant', '                    assignValue(object, "constructor", new FieldData(fmeta), () -> Reflect.get(fobj, fmeta.field), val -> Reflect.set(fobj, fmeta.field, val), parser.unitType(jsv), true);', 'parser.unitType callee-result.'),
    }
    method_outputs = {
        'ops': a('Array', '            visit(object);', 'Callee and warn ops in Java evaluation order.'),
        'warnings': a('Array', '                    warn("Content \'@\' cannot be assigned.", field);', 'Formatted warn messages in Java order.'),
        'returned_early': a('bool', '        if(field == null || field.isEmpty()) return;', 'True when a Java return leg is taken.'),
        'branch': a('String', '            if(object == root){', 'Branch taken.'),
        'final_field': a('Variant', '                field = path[path.length - 1];', 'Field after nested path resolution.'),
        'parent_object': a('Variant', '                    parentObject = object;', 'Parent object after nested resolution.'),
        'parent_field': a('Variant', '                    parentField = path[i];', 'Parent field after nested resolution.'),
        'visit_truncate_to': a('Variant', '            visitStack.truncate(oldLength);', 'Finally truncate target; null when return precedes the try.'),
        'multi_add': a('Variant', '                    boolean multiAdd;', 'Multi-add flag for + legs, null otherwise.'),
        'meta_used': a('Variant', '                    var meta = new FieldData(metadata.type.isArray() ? metadata.type.getComponentType() : metadata.elementType, null, null);', 'FieldData descriptor handed to assignValue.'),
        'throws': a('bool', '    void assign(Object object, String field, Object value, @Nullable FieldData metadata, @Nullable Object parentObject, @Nullable String parentField) throws Exception{', 'True when the Java body throws (null metadata deref, empty split path).'),
        'error_kind': a('Variant', '    void assign(Object object, String field, Object value, @Nullable FieldData metadata, @Nullable Object parentObject, @Nullable String parentField) throws Exception{', 'null_pointer / array_index_out_of_bounds / null.'),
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
        ('N2853', OWNER, 'source_data_patcher_assign_state', JAVA_FILE, 'mindustry.mod.DataPatcher', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed DataPatcher.assign(Object,String,Object,FieldData,Object,String) state from DataPatcher.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed DataPatcher.assign(Object,String,Object,FieldData,Object,String) state from DataPatcher.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2853', {})
    source_symbols.upsert_source_slice(GODOT, 'N2853', dict(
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
