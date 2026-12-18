"""ContentParser.readFields(Object,JsonValue) register (N2852).

ContentParser.readFields(Object,JsonValue) (core/src/mindustry/mod/ContentParser.java:1270-1422) is C8-41 SLOT-C2 part 2 (Tier C, split one method per slice, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-18 (descriptor JsonValue/class-map, precedent N2851 internalRead): descriptor/callee-result only, no F1-F6 body (in particular no F2 JsonIO-string body), no twin-register.
Field metadata, parser.readValue, field get/set, TechTree lookup and the queued postread lambda state arrive as descriptors; the lambda body is modeled as postread_ops, not executed against live content.

NOT a twin-register: CLEAN verified at HEAD 1f188bd6: java_method prefix ContentParser.readFields( hits only the three-argument overload owned by N2807 (read_fields_strip), the two-argument decl and distinctive body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2852 free. No twin-register needed.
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
PROOF = '/root/C08ContentParserReadFieldsProof'
OWNER = 'SourceContentParserState.source_content_parser_read_fields_state'
TESTS = ['test_c08_content_parser_read_fields_registration', 'test_all_c08_content_parser_read_fields_input_evidence_is_exact', 'test_content_parser_read_fields_state', 'test_reference_graph_and_actual_c08_content_parser_read_fields']
SLICE_SOURCES = ['core/src/mindustry/mod/ContentParser.java']
EXACT_EXPRS = ['    void readFields(Object object, JsonValue jsonMap){', '        if(!jsonMap.isObject()) throw new SerializationException("Expecting an object, but found: \'" + jsonMap + "\'");', '        JsonValue research = jsonMap.remove("research");', '        toBeParsed.remove(object);', '        var type = object.getClass();', '        var fields = parser.getFields(type);', '        for(JsonValue child = jsonMap.child; child != null; child = child.next){', '            FieldMetadata metadata = fields.get(child.name().replace(" ", "_"));', '            if(metadata == null){', '                if(ignoreUnknownFields){', '                    warn("@Unknown field \'@\' for class \'@\'", currentContent == null ? "" : "[" + currentContent.minfo.sourceFile.name() + "]: ", child.name, type.getSimpleName());', '                    continue;', '                }else{', '                    SerializationException ex = new SerializationException("Field not found: " + child.name + " (" + type.getName() + ")");', '                    ex.addTrace(child.trace());', '                    throw ex;', '                }', '            }', '            Field field = metadata.field;', '            try{', '                if(child.isObject() && child.has("add") && (Seq.class.isAssignableFrom(field.getType()) || ObjectSet.class.isAssignableFrom(field.getType()))){', '                    Object readField = parser.readValue(field.getType(), metadata.elementType, child.get("add"), metadata.keyType);', '                    Object fieldObj = field.get(object);', '                    if(fieldObj instanceof ObjectSet set){', '                        set.addAll((ObjectSet)readField);', '                    }else if(fieldObj instanceof Seq seq){', '                        seq.addAll((Seq)readField);', '                    }else{', '                        throw new SerializationException("This should be impossible");', '                    }', '                    boolean isMap = ObjectMap.class.isAssignableFrom(field.getType()) || ObjectIntMap.class.isAssignableFrom(field.getType()) || ObjectFloatMap.class.isAssignableFrom(field.getType());', '                    boolean mergeMap = isMap && child.has("add") && child.get("add").isBoolean() && child.getBoolean("add", false);', '                    if(mergeMap){', '                        child.remove("add");', '                    Object readField = parser.readValue(field.getType(), metadata.elementType, child, metadata.keyType);', '                    //if a map has add: true, add its contents to the map instead', '                    if(mergeMap && (fieldObj instanceof ObjectMap<?,?> || fieldObj instanceof ObjectIntMap<?> || fieldObj instanceof ObjectFloatMap<?>)){', '                        if(field.get(object) instanceof ObjectMap<?,?> baseMap){', '                            baseMap.putAll((ObjectMap)readField);', '                        }else if(field.get(object) instanceof ObjectIntMap<?> baseMap){', '                            baseMap.putAll((ObjectIntMap)readField);', '                        }else if(field.get(object) instanceof ObjectFloatMap<?> baseMap){', '                            baseMap.putAll((ObjectFloatMap)readField);', '                        }', '                        field.set(object, readField);', '            }catch(IllegalAccessException ex){', '                throw new SerializationException("Error accessing field: " + field.getName() + " (" + type.getName() + ")", ex);', '            }catch(SerializationException ex){', '                ex.addTrace(field.getName() + " (" + type.getName() + ")");', '                throw ex;', '            }catch(RuntimeException runtimeEx){', '                SerializationException ex = new SerializationException(runtimeEx);', '                ex.addTrace(child.trace());', '        }', '        if(object instanceof UnlockableContent unlock && research != null){', '            if(!allowPatching){', '                warn("Modifying the tech tree is not allowed (@)", currentFile);', '                return;', '            //add research tech node', '            String researchName;', '            ItemStack[] customRequirements;', '            //research can be a single string or an object with parent and requirements', '            if(research.isString()){', '                researchName = research.asString();', '                customRequirements = null;', '            }else{', '                researchName = research.getString("parent", null);', '                customRequirements = research.has("requirements") ? parser.readValue(ItemStack[].class, research.get("requirements")) : null;', '            //remove old node', '            TechNode lastNode = TechTree.all.find(t -> t.content == unlock);', '            if(lastNode != null){', '                lastNode.remove();', '            TechNode node = new TechNode(null, unlock, customRequirements == null ? ItemStack.empty : customRequirements);', '            LoadedMod cur = currentMod;', '            Fi file = currentFile;', '            postreads.add(() -> {', '                currentContent = unlock;', '                currentMod = cur;', '                currentFile = file;', '                //add custom objectives', '                if(research.has("objectives")){', '                    node.objectives.addAll(parser.readValue(Objective[].class, research.get("objectives")));', '                //all items have a produce requirement unless already specified', '                if((unlock instanceof Item || unlock instanceof Liquid) && !node.objectives.contains(o -> o instanceof Produce p && p.content == unlock)){', '                    node.objectives.add(new Produce(unlock));', '                //remove old node from parent', '                if(node.parent != null){', '                    node.parent.children.remove(node);', '                if(customRequirements == null){', '                    node.setupRequirements(unlock.researchRequirements());', '                if(research.has("planet")){', '                    node.planet = find(ContentType.planet, research.getString("planet"));', '                if(research.getBoolean("root", false)){', '                    node.name = research.getString("name", unlock.name);', '                    node.requiresUnlock = research.getBoolean("requiresUnlock", false);', '                    TechTree.roots.add(node);', '                    if(researchName != null){', '                        //find parent node.', '                        TechNode parent = TechTree.all.find(t -> t.content.name.equals(researchName) || t.content.name.equals(currentMod.name + "-" + researchName) || t.content.name.equals(SaveVersion.mapFallback(researchName)));', '                        if(parent == null){', '                            warn("Content \'" + researchName + "\' isn\'t in the tech tree, but \'" + unlock.name + "\' requires it to be researched.");', '                        }else{', '                            //add this node to the parent', '                            if(!parent.children.contains(node)){', '                                parent.children.add(node);', '                            }', '                            //reparent the node', '                            node.parent = parent;', '                            node.planet = parent.planet;', '                        warn(unlock.name + " is not a root node, and does not have a `parent: ` property. Ignoring.");', '            });', '    }']
JAVA_METHOD = 'ContentParser.readFields(Object,JsonValue)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ContentParser.readFields(Object,JsonValue) Windows Godot proof -- debt in GOAL.md section 5: the N2852 proof runs headless on Linux here and waits for a Windows Godot run.', 'ContentParser.readFields(Object,JsonValue) is CLEAN, verified at HEAD 1f188bd6: java_method prefix hits only the three-argument overload owned by N2807, two-argument decl and distinctive body literals 0-hit in ledger exact_exprs, registry stem and GD symbol 0-hit, N2852 free. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-18 (descriptor JsonValue/class-map, precedent N2851 internalRead): descriptor/callee-result only, no F1-F6 body (in particular no F2 JsonIO-string body), no twin-register.', 'Field metadata, parser.readValue, field get/set, TechTree lookup and queued postread lambda state are descriptors; the lambda is modeled as postread_ops, not executed against live content.', 'CANONICAL-ONLY slice (no java_source under /type/): no mirror contract is created in the type JSONs for N2852.']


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
        'object_name': a('Variant', '    void readFields(Object object, JsonValue jsonMap){', 'Object descriptor token.'),
        'type_name': a('String', '        var type = object.getClass();', 'object.getClass().getName() result.'),
        'type_simple_name': a('String', '                    warn("@Unknown field \'@\' for class \'@\'", currentContent == null ? "" : "[" + currentContent.minfo.sourceFile.name() + "]: ", child.name, type.getSimpleName());', 'type.getSimpleName() result.'),
        'json_is_object': a('bool', '        if(!jsonMap.isObject()) throw new SerializationException("Expecting an object, but found: \'" + jsonMap + "\'");', 'jsonMap.isObject() result.'),
        'json_repr': a('String', '        if(!jsonMap.isObject()) throw new SerializationException("Expecting an object, but found: \'" + jsonMap + "\'");', 'jsonMap toString for the exact throw message.'),
        'research': a('Variant', '        JsonValue research = jsonMap.remove("research");', 'Removed research JsonValue descriptor, null when absent.'),
        'children': a('Array', '        for(JsonValue child = jsonMap.child; child != null; child = child.next){', 'JsonValue children with field metadata descriptors in Java order.'),
        'ignore_unknown_fields': a('bool', '                if(ignoreUnknownFields){', 'ignoreUnknownFields field.'),
        'current_content_source': a('Variant', '                    warn("@Unknown field \'@\' for class \'@\'", currentContent == null ? "" : "[" + currentContent.minfo.sourceFile.name() + "]: ", child.name, type.getSimpleName());', 'currentContent.minfo.sourceFile.name(), null when currentContent is null.'),
        'allow_patching': a('bool', '            if(!allowPatching){', 'allowPatching field.'),
        'current_file': a('Variant', '                warn("Modifying the tech tree is not allowed (@)", currentFile);', 'currentFile descriptor, null allowed.'),
        'is_unlockable': a('bool', '        if(object instanceof UnlockableContent unlock && research != null){', 'object instanceof UnlockableContent result.'),
        'unlock_name': a('Variant', '                        warn(unlock.name + " is not a root node, and does not have a `parent: ` property. Ignoring.");', 'unlock.name when unlockable.'),
        'unlock_kind': a('Variant', '                if((unlock instanceof Item || unlock instanceof Liquid) && !node.objectives.contains(o -> o instanceof Produce p && p.content == unlock)){', 'UnlockableContent kind name for the Produce check.'),
        'current_mod_name': a('Variant', '                        TechNode parent = TechTree.all.find(t -> t.content.name.equals(researchName) || t.content.name.equals(currentMod.name + "-" + researchName) || t.content.name.equals(SaveVersion.mapFallback(researchName)));', 'currentMod.name at postread time, null allowed.'),
        'current_mod': a('Variant', '            LoadedMod cur = currentMod;', 'currentMod descriptor captured by the postread.'),
        'last_node': a('Variant', '            TechNode lastNode = TechTree.all.find(t -> t.content == unlock);', 'Existing TechNode for the content, null when none.'),
        'node_parent': a('Variant', '                if(node.parent != null){', 'node.parent at postread time, null allowed.'),
        'node_objectives_contains_produce': a('bool', '                if((unlock instanceof Item || unlock instanceof Liquid) && !node.objectives.contains(o -> o instanceof Produce p && p.content == unlock)){', 'Produce objective already present at postread time.'),
        'parent_found': a('Variant', '                        TechNode parent = TechTree.all.find(t -> t.content.name.equals(researchName) || t.content.name.equals(currentMod.name + "-" + researchName) || t.content.name.equals(SaveVersion.mapFallback(researchName)));', 'Parent TechNode found by the three name forms, null when none.'),
        'parent_planet': a('Variant', '                            node.planet = parent.planet;', 'parent.planet descriptor.'),
        'parent_children_contains': a('bool', '                            if(!parent.children.contains(node)){', 'Parent already contains the node.'),
        'research_requirements_result': a('Variant', '                    node.setupRequirements(unlock.researchRequirements());', 'unlock.researchRequirements() callee-result.'),
        'planet_find_result': a('Variant', '                    node.planet = find(ContentType.planet, research.getString("planet"));', 'find(ContentType.planet, name) callee-result.'),
        'map_fallback_name': a('Variant', '                        TechNode parent = TechTree.all.find(t -> t.content.name.equals(researchName) || t.content.name.equals(currentMod.name + "-" + researchName) || t.content.name.equals(SaveVersion.mapFallback(researchName)));', 'SaveVersion.mapFallback(researchName) callee-result.'),
    }
    method_outputs = {
        'throws': a('bool', '        if(!jsonMap.isObject()) throw new SerializationException("Expecting an object, but found: \'" + jsonMap + "\'");', 'True when the Java body throws.'),
        'error_kind': a('Variant', '                    SerializationException ex = new SerializationException("Field not found: " + child.name + " (" + type.getName() + ")");', 'serialization or null.'),
        'error_message': a('Variant', '                    SerializationException ex = new SerializationException("Field not found: " + child.name + " (" + type.getName() + ")");', 'Exact Java exception message; null when no throw.'),
        'error_traces': a('Array', '                    ex.addTrace(child.trace());', 'addTrace arguments in Java order.'),
        'ops': a('Array', '        var fields = parser.getFields(type);', 'Callee and warn ops in Java evaluation order.'),
        'applied': a('Array', '                        field.set(object, readField);', 'Field mutations applied before any throw, in Java order.'),
        'research_removed': a('bool', '        JsonValue research = jsonMap.remove("research");', 'Research key removed from jsonMap.'),
        'to_be_parsed_removed': a('bool', '        toBeParsed.remove(object);', 'toBeParsed.remove(object) reached.'),
        'returned_early': a('bool', '                warn("Modifying the tech tree is not allowed (@)", currentFile);', 'allowPatching false return taken.'),
        'postread_added': a('bool', '            postreads.add(() -> {', 'Postread lambda queued.'),
        'node': a('Variant', '            TechNode node = new TechNode(null, unlock, customRequirements == null ? ItemStack.empty : customRequirements);', 'Created TechNode descriptor, null when none.'),
        'postread_ops': a('Array', '            postreads.add(() -> {', 'Ops the queued lambda performs, in Java order.'),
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
        ('N2852', OWNER, 'source_content_parser_read_fields_state', JAVA_FILE, 'mindustry.mod.ContentParser', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentParser.readFields(Object,JsonValue) state from ContentParser.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentParser.readFields(Object,JsonValue) state from ContentParser.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2852', {})
    source_symbols.upsert_source_slice(GODOT, 'N2852', dict(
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
