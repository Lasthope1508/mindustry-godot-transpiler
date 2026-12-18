import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserReadFieldsProof.gd'

PROOF_KEYS = ['read_fields_not_object', 'read_fields_unknown_field', 'read_fields_add_seq_set', 'read_fields_merge_map', 'read_fields_field_errors', 'read_fields_research_string', 'read_fields_research_object_root', 'read_fields_research_warns']

EXPECTED_EXPRS = ['    void readFields(Object object, JsonValue jsonMap){', '        if(!jsonMap.isObject()) throw new SerializationException("Expecting an object, but found: \'" + jsonMap + "\'");', '        JsonValue research = jsonMap.remove("research");', '        toBeParsed.remove(object);', '        var type = object.getClass();', '        var fields = parser.getFields(type);', '        for(JsonValue child = jsonMap.child; child != null; child = child.next){', '            FieldMetadata metadata = fields.get(child.name().replace(" ", "_"));', '            if(metadata == null){', '                if(ignoreUnknownFields){', '                    warn("@Unknown field \'@\' for class \'@\'", currentContent == null ? "" : "[" + currentContent.minfo.sourceFile.name() + "]: ", child.name, type.getSimpleName());', '                    continue;', '                }else{', '                    SerializationException ex = new SerializationException("Field not found: " + child.name + " (" + type.getName() + ")");', '                    ex.addTrace(child.trace());', '                    throw ex;', '                }', '            }', '            Field field = metadata.field;', '            try{', '                if(child.isObject() && child.has("add") && (Seq.class.isAssignableFrom(field.getType()) || ObjectSet.class.isAssignableFrom(field.getType()))){', '                    Object readField = parser.readValue(field.getType(), metadata.elementType, child.get("add"), metadata.keyType);', '                    Object fieldObj = field.get(object);', '                    if(fieldObj instanceof ObjectSet set){', '                        set.addAll((ObjectSet)readField);', '                    }else if(fieldObj instanceof Seq seq){', '                        seq.addAll((Seq)readField);', '                    }else{', '                        throw new SerializationException("This should be impossible");', '                    }', '                    boolean isMap = ObjectMap.class.isAssignableFrom(field.getType()) || ObjectIntMap.class.isAssignableFrom(field.getType()) || ObjectFloatMap.class.isAssignableFrom(field.getType());', '                    boolean mergeMap = isMap && child.has("add") && child.get("add").isBoolean() && child.getBoolean("add", false);', '                    if(mergeMap){', '                        child.remove("add");', '                    Object readField = parser.readValue(field.getType(), metadata.elementType, child, metadata.keyType);', '                    //if a map has add: true, add its contents to the map instead', '                    if(mergeMap && (fieldObj instanceof ObjectMap<?,?> || fieldObj instanceof ObjectIntMap<?> || fieldObj instanceof ObjectFloatMap<?>)){', '                        if(field.get(object) instanceof ObjectMap<?,?> baseMap){', '                            baseMap.putAll((ObjectMap)readField);', '                        }else if(field.get(object) instanceof ObjectIntMap<?> baseMap){', '                            baseMap.putAll((ObjectIntMap)readField);', '                        }else if(field.get(object) instanceof ObjectFloatMap<?> baseMap){', '                            baseMap.putAll((ObjectFloatMap)readField);', '                        }', '                        field.set(object, readField);', '            }catch(IllegalAccessException ex){', '                throw new SerializationException("Error accessing field: " + field.getName() + " (" + type.getName() + ")", ex);', '            }catch(SerializationException ex){', '                ex.addTrace(field.getName() + " (" + type.getName() + ")");', '                throw ex;', '            }catch(RuntimeException runtimeEx){', '                SerializationException ex = new SerializationException(runtimeEx);', '                ex.addTrace(child.trace());', '        }', '        if(object instanceof UnlockableContent unlock && research != null){', '            if(!allowPatching){', '                warn("Modifying the tech tree is not allowed (@)", currentFile);', '                return;', '            //add research tech node', '            String researchName;', '            ItemStack[] customRequirements;', '            //research can be a single string or an object with parent and requirements', '            if(research.isString()){', '                researchName = research.asString();', '                customRequirements = null;', '            }else{', '                researchName = research.getString("parent", null);', '                customRequirements = research.has("requirements") ? parser.readValue(ItemStack[].class, research.get("requirements")) : null;', '            //remove old node', '            TechNode lastNode = TechTree.all.find(t -> t.content == unlock);', '            if(lastNode != null){', '                lastNode.remove();', '            TechNode node = new TechNode(null, unlock, customRequirements == null ? ItemStack.empty : customRequirements);', '            LoadedMod cur = currentMod;', '            Fi file = currentFile;', '            postreads.add(() -> {', '                currentContent = unlock;', '                currentMod = cur;', '                currentFile = file;', '                //add custom objectives', '                if(research.has("objectives")){', '                    node.objectives.addAll(parser.readValue(Objective[].class, research.get("objectives")));', '                //all items have a produce requirement unless already specified', '                if((unlock instanceof Item || unlock instanceof Liquid) && !node.objectives.contains(o -> o instanceof Produce p && p.content == unlock)){', '                    node.objectives.add(new Produce(unlock));', '                //remove old node from parent', '                if(node.parent != null){', '                    node.parent.children.remove(node);', '                if(customRequirements == null){', '                    node.setupRequirements(unlock.researchRequirements());', '                if(research.has("planet")){', '                    node.planet = find(ContentType.planet, research.getString("planet"));', '                if(research.getBoolean("root", false)){', '                    node.name = research.getString("name", unlock.name);', '                    node.requiresUnlock = research.getBoolean("requiresUnlock", false);', '                    TechTree.roots.add(node);', '                    if(researchName != null){', '                        //find parent node.', '                        TechNode parent = TechTree.all.find(t -> t.content.name.equals(researchName) || t.content.name.equals(currentMod.name + "-" + researchName) || t.content.name.equals(SaveVersion.mapFallback(researchName)));', '                        if(parent == null){', '                            warn("Content \'" + researchName + "\' isn\'t in the tech tree, but \'" + unlock.name + "\' requires it to be researched.");', '                        }else{', '                            //add this node to the parent', '                            if(!parent.children.contains(node)){', '                                parent.children.add(node);', '                            }', '                            //reparent the node', '                            node.parent = parent;', '                            node.planet = parent.planet;', '                        warn(unlock.name + " is not a root node, and does not have a `parent: ` property. Ignoring.");', '            });', '    }']

INPUT_SYMBOLS = ['source_content_parser_read_fields_state_input.object_name', 'source_content_parser_read_fields_state_input.type_name', 'source_content_parser_read_fields_state_input.type_simple_name', 'source_content_parser_read_fields_state_input.json_is_object', 'source_content_parser_read_fields_state_input.json_repr', 'source_content_parser_read_fields_state_input.research', 'source_content_parser_read_fields_state_input.children', 'source_content_parser_read_fields_state_input.ignore_unknown_fields', 'source_content_parser_read_fields_state_input.current_content_source', 'source_content_parser_read_fields_state_input.allow_patching', 'source_content_parser_read_fields_state_input.current_file', 'source_content_parser_read_fields_state_input.is_unlockable', 'source_content_parser_read_fields_state_input.unlock_name', 'source_content_parser_read_fields_state_input.unlock_kind', 'source_content_parser_read_fields_state_input.current_mod_name', 'source_content_parser_read_fields_state_input.current_mod', 'source_content_parser_read_fields_state_input.last_node', 'source_content_parser_read_fields_state_input.node_parent', 'source_content_parser_read_fields_state_input.node_objectives_contains_produce', 'source_content_parser_read_fields_state_input.parent_found', 'source_content_parser_read_fields_state_input.parent_planet', 'source_content_parser_read_fields_state_input.parent_children_contains', 'source_content_parser_read_fields_state_input.research_requirements_result', 'source_content_parser_read_fields_state_input.planet_find_result', 'source_content_parser_read_fields_state_input.map_fallback_name', 'source_content_parser_read_fields_state_result.throws', 'source_content_parser_read_fields_state_result.error_kind', 'source_content_parser_read_fields_state_result.error_message', 'source_content_parser_read_fields_state_result.error_traces', 'source_content_parser_read_fields_state_result.ops', 'source_content_parser_read_fields_state_result.applied', 'source_content_parser_read_fields_state_result.research_removed', 'source_content_parser_read_fields_state_result.to_be_parsed_removed', 'source_content_parser_read_fields_state_result.returned_early', 'source_content_parser_read_fields_state_result.postread_added', 'source_content_parser_read_fields_state_result.node', 'source_content_parser_read_fields_state_result.postread_ops']


class C08ContentParserReadFieldsTests(unittest.TestCase):
    def test_c08_content_parser_read_fields_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2852']['java_method'], 'ContentParser.readFields(Object,JsonValue)')
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2852']['source_symbols'])
        self.assertEqual(ledger['N2852']['godot_owner'], 'SourceContentParserState.source_content_parser_read_fields_state')
        self.assertEqual(ledger['N2852']['runtime_proof'], '/root/C08ContentParserReadFieldsProof')
        for name in ['test_c08_content_parser_read_fields_registration', 'test_all_c08_content_parser_read_fields_input_evidence_is_exact', 'test_content_parser_read_fields_state', 'test_reference_graph_and_actual_c08_content_parser_read_fields']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2852']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_read_fields_state'))
        self.assertTrue(ledger['N2852']['deferred_exprs'])

    def test_all_c08_content_parser_read_fields_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_read_fields_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2852']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_read_fields_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_read_fields_strip_state('), state_text.index('static func source_content_parser_read_fields_state('))
        self.assertLess(state_text.index('static func source_content_parser_read_fields_state('), state_text.index('static func source_content_parser_resolve_def_state('))
        self.assertIn('static func source_content_parser_read_fields_state(object_name: Variant, type_name: String, type_simple_name: String, json_is_object: bool, json_repr: String, research: Variant, children: Array, ignore_unknown_fields: bool, current_content_source: Variant, allow_patching: bool, current_file: Variant, is_unlockable: bool, unlock_name: Variant, unlock_kind: Variant, current_mod_name: Variant, current_mod: Variant, last_node: Variant, node_parent: Variant, node_objectives_contains_produce: bool, parent_found: Variant, parent_planet: Variant, parent_children_contains: bool, research_requirements_result: Variant, planet_find_result: Variant, map_fallback_name: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_read_fields(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserReadFieldsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_READ_FIELDS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
