"""ContentParser.internalRead(Class<T>,Class,JsonValue,Class) register (N2851).

ContentParser.internalRead(Class<T>,Class,JsonValue,Class) (core/src/mindustry/mod/ContentParser.java:441-521) is C8-41 SLOT-C2 part 1 (Tier C, split one method per slice, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-18 (descriptor JsonValue/class-map, precedent N2822 readValue): descriptor/callee-result only, no F1-F6 body (in particular no F2 JsonIO-string body), no twin-register.
Anonymous Json parser override; class parser, Env Reflect, fromJson, content unit/block, locate, getByName and super.readValue bodies are callee-result descriptors, not ported.

NOT a twin-register: CLEAN verified at HEAD 7f472050: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs (the N2822 call line is caller evidence only and its deferred note reserved this slot), registry stem and GD symbol 0-hit, N2851 free. No twin-register needed.
One slice source for the method itself: core/src/mindustry/mod/ContentParser.java.
CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/mod/ContentParser.java'
PROOF = '/root/C08ContentParserInternalReadProof'
OWNER = 'SourceContentParserState.source_content_parser_internal_read_state'
TESTS = ['test_c08_content_parser_internal_read_registration', 'test_all_c08_content_parser_internal_read_input_evidence_is_exact', 'test_content_parser_internal_read_state', 'test_reference_graph_and_actual_c08_content_parser_internal_read']
SLICE_SOURCES = ['core/src/mindustry/mod/ContentParser.java']
EXACT_EXPRS = ['        private <T> T internalRead(Class<T> type, Class elementType, JsonValue jsonData, Class keyType){', '            if(type != null){', '                if(classParsers.containsKey(type)){', '                    try{', '                        return (T)classParsers.get(type).parse(type, jsonData);', '                    }catch(Exception e){', '                        if(e instanceof RuntimeException rt){', '                            throw rt;', '                        }', '                        throw new RuntimeException(e);', '                    }', '                }', '                if((type == int.class || type == Integer.class) && jsonData.isArray()){', '                    int value = 0;', '                    for(var str : jsonData){', '                        if(!str.isString()) throw new SerializationException("Integer bitfield values must all be strings. Found: " + str);', '                        String field = str.asString();', '                        value |= Reflect.<Integer>get(Env.class, field);', '                    }', '                    return (T)(Integer)value;', '                }', '                if(type == ItemStack.class && jsonData.isString() && jsonData.asString().contains("/")){', '                    String[] split = jsonData.asString().split("/");', '                    return (T)fromJson(ItemStack.class, "{item: " + split[0] + ", amount: " + split[1] + "}");', '                }', '                if(type == PayloadStack.class && jsonData.isString() && jsonData.asString().contains("/")){', '                    String[] split = jsonData.asString().split("/");', '                    int number = Strings.parseInt(split[1], 1);', '                    UnlockableContent cont = content.unit(split[0]) == null ? content.block(split[0]) : content.unit(split[0]);', '                    return (T)new PayloadStack(cont == null ? Blocks.router : cont, number);', '                }', '                if(jsonData.isString() && jsonData.asString().contains("/")){', '                    String[] split = jsonData.asString().split("/");', '                    if(type == LiquidStack.class){', '                        return (T)fromJson(LiquidStack.class, "{liquid: " + split[0] + ", amount: " + split[1] + "}");', '                    }else if(type == ConsumeLiquid.class){', '                        return (T)fromJson(ConsumeLiquid.class, "{liquid: " + split[0] + ", amount: " + split[1] + "}");', '                    }', '                }', '                if(type == Rect.class && jsonData.isArray() && jsonData.size == 4){', '                    return (T)new Rect(jsonData.get(0).asFloat(), jsonData.get(1).asFloat(), jsonData.get(2).asFloat(), jsonData.get(3).asFloat());', '                }', '                if(type == UnlockableContent.class){', '                    for(ContentType c : typesToSearch){', '                        T found = (T)locate(c, jsonData.asString());', '                        if(found != null){', '                            return found;', '                        }', '                    }', '                    throw new IllegalArgumentException("\\"" + jsonData.name + "\\": No content found with name \'" + jsonData.asString() + "\'.");', '                }', '                if(Content.class.isAssignableFrom(type)){', '                    ContentType ctype = contentTypes.getThrow(type, () -> new IllegalArgumentException("No content type for class: " + type.getSimpleName()));', '                    String prefix = currentMod != null ? currentMod.name + "-" : "";', '                    T one = (T)Vars.content.getByName(ctype, prefix + jsonData.asString());', '                    if(one != null) return one;', '                    T two = (T)Vars.content.getByName(ctype, jsonData.asString());', '                    if(two != null) return two;', '                    throw new IllegalArgumentException((jsonData.name == null ? "" : "\\"" + jsonData.name + "\\": ") + "No " + ctype + " found with name \'" + jsonData.asString() + "\'.\\nMake sure \'" + jsonData.asString() + "\' is spelled correctly, and that it really exists!\\nThis may also occur because its file failed to parse.");', '                }', '            }', '            return super.readValue(type, elementType, jsonData, keyType);', '        }']
JAVA_METHOD = 'ContentParser.internalRead(Class<T>,Class,JsonValue,Class)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ContentParser.internalRead(Class<T>,Class,JsonValue,Class) Windows Godot proof -- debt in GOAL.md section 5: the N2851 proof runs headless on Linux here and waits for a Windows Godot run.', 'ContentParser.internalRead(Class<T>,Class,JsonValue,Class) is CLEAN, verified at HEAD 7f472050: java_method prefix 0-hit in the ledger (exact, shorthand and raw forms, overload-aware), distinctive decl/body literals 0-hit in ledger exact_exprs (the N2822 call line T t = internalRead(...) is caller evidence only and its deferred note reserved this slot), registry stem and GD symbol 0-hit, N2851 free. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-18 (descriptor JsonValue/class-map, precedent N2822 readValue): descriptor/callee-result only, no F1-F6 body (in particular no F2 JsonIO-string body), no twin-register.', 'Anonymous Json parser override inside ContentParser; class parser, Env Reflect, fromJson, content unit/block, locate, getByName and super.readValue bodies are callee-result descriptors, not ported.', 'CANONICAL-ONLY slice (no java_source under /type/): no mirror contract is created in the type JSONs for N2851.']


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
        'type_name': a('Variant', '        private <T> T internalRead(Class<T> type, Class elementType, JsonValue jsonData, Class keyType){', 'Requested type by name, null allowed.'),
        'element_type_name': a('Variant', '        private <T> T internalRead(Class<T> type, Class elementType, JsonValue jsonData, Class keyType){', 'Element type by name, null allowed.'),
        'key_type_name': a('Variant', '        private <T> T internalRead(Class<T> type, Class elementType, JsonValue jsonData, Class keyType){', 'Key type by name, null allowed.'),
        'json_is_array': a('bool', '                if((type == int.class || type == Integer.class) && jsonData.isArray()){', 'jsonData.isArray() result, evaluated only for int/Integer and Rect types.'),
        'json_is_string': a('bool', '                if(jsonData.isString() && jsonData.asString().contains("/")){', 'jsonData.isString() result.'),
        'json_string': a('String', '                if(jsonData.isString() && jsonData.asString().contains("/")){', 'jsonData.asString() result.'),
        'json_name': a('Variant', '                    throw new IllegalArgumentException("\\"" + jsonData.name + "\\": No content found with name \'" + jsonData.asString() + "\'.");', 'jsonData.name, null allowed.'),
        'json_size': a('int', '                if(type == Rect.class && jsonData.isArray() && jsonData.size == 4){', 'jsonData.size, checked only for Rect arrays.'),
        'json_children': a('Array', '                    for(var str : jsonData){', 'JsonValue children as [is_string, as_string, repr] descriptors.'),
        'json_floats': a('Array', '                    return (T)new Rect(jsonData.get(0).asFloat(), jsonData.get(1).asFloat(), jsonData.get(2).asFloat(), jsonData.get(3).asFloat());', 'jsonData.get(i).asFloat() results for the Rect case.'),
        'has_class_parser': a('bool', '                if(classParsers.containsKey(type)){', 'classParsers.containsKey(type) result.'),
        'class_parser_result': a('Variant', '                        return (T)classParsers.get(type).parse(type, jsonData);', 'classParsers.get(type).parse(type, jsonData) callee-result.'),
        'class_parser_error': a('Variant', '                    }catch(Exception e){', 'Parse exception descriptor {runtime, message}, null when parse succeeds.'),
        'env_values': a('Dictionary', '                        value |= Reflect.<Integer>get(Env.class, field);', 'Reflect.get(Env.class, field) callee-results by field name.'),
        'from_json_result': a('Variant', '                    return (T)fromJson(ItemStack.class, "{item: " + split[0] + ", amount: " + split[1] + "}");', 'fromJson callee-result for the slash syntax cases.'),
        'payload_unit': a('Variant', '                    UnlockableContent cont = content.unit(split[0]) == null ? content.block(split[0]) : content.unit(split[0]);', 'content.unit(split[0]) callee-result, null allowed.'),
        'payload_block': a('Variant', '                    UnlockableContent cont = content.unit(split[0]) == null ? content.block(split[0]) : content.unit(split[0]);', 'content.block(split[0]) callee-result, evaluated only when the unit lookup is null.'),
        'locate_results': a('Dictionary', '                        T found = (T)locate(c, jsonData.asString());', 'locate(c, name) callee-results by ContentType name.'),
        'is_content_assignable': a('bool', '                if(Content.class.isAssignableFrom(type)){', 'Content.class.isAssignableFrom(type) result.'),
        'content_type': a('Variant', '                    ContentType ctype = contentTypes.getThrow(type, () -> new IllegalArgumentException("No content type for class: " + type.getSimpleName()));', 'contentTypes.getThrow result, null when the class has no content type.'),
        'type_simple_name': a('String', '                    ContentType ctype = contentTypes.getThrow(type, () -> new IllegalArgumentException("No content type for class: " + type.getSimpleName()));', 'type.getSimpleName() result.'),
        'current_mod_name': a('Variant', '                    String prefix = currentMod != null ? currentMod.name + "-" : "";', 'currentMod.name, null when currentMod is null.'),
        'content_by_name': a('Dictionary', '                    T one = (T)Vars.content.getByName(ctype, prefix + jsonData.asString());', 'Vars.content.getByName callee-results by lookup name.'),
        'super_result': a('Variant', '            return super.readValue(type, elementType, jsonData, keyType);', 'super.readValue callee-result descriptor.'),
    }
    method_outputs = {
        'result': a('Variant', '            return super.readValue(type, elementType, jsonData, keyType);', 'Parsed result descriptor, by identity for callee-results.'),
        'branch': a('String', '            if(type != null){', 'Taken Java branch name.'),
        'throws': a('bool', '                            throw rt;', 'True when the Java body throws.'),
        'error_kind': a('Variant', '                        throw new RuntimeException(e);', 'serialization, runtime, runtime_wrapped, illegal_argument or index_out_of_bounds; null when no throw.'),
        'error_message': a('Variant', '                    throw new IllegalArgumentException("\\"" + jsonData.name + "\\": No content found with name \'" + jsonData.asString() + "\'.");', 'Exact Java exception message; null when no throw.'),
        'ops': a('Array', '                if(classParsers.containsKey(type)){', 'Callee ops in Java evaluation order.'),
        'payload_block_checked': a('bool', '                    UnlockableContent cont = content.unit(split[0]) == null ? content.block(split[0]) : content.unit(split[0]);', 'Short-circuit pin: content.block evaluated only when content.unit is null.'),
        'array_checked': a('bool', '                if((type == int.class || type == Integer.class) && jsonData.isArray()){', 'Short-circuit pin: isArray evaluated only for int/Integer and Rect types.'),
        'string_checked': a('bool', '                if(type == ItemStack.class && jsonData.isString() && jsonData.asString().contains("/")){', 'Short-circuit pin: isString evaluation reached.'),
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
        ('N2851', OWNER, 'source_content_parser_internal_read_state', JAVA_FILE, 'mindustry.mod.ContentParser', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentParser.internalRead(Class<T>,Class,JsonValue,Class) state from ContentParser.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentParser.internalRead(Class<T>,Class,JsonValue,Class) state from ContentParser.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2851', {})
    source_symbols.upsert_source_slice(GODOT, 'N2851', dict(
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
