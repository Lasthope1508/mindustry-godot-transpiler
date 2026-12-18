import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserInternalReadProof.gd'

PROOF_KEYS = ['internal_read_class_parser', 'internal_read_env_bits', 'internal_read_item_payload_slash', 'internal_read_liquid_rect', 'internal_read_unlockable_locate', 'internal_read_content_lookup', 'internal_read_throw_messages', 'internal_read_super_fallthrough']

EXPECTED_EXPRS = ['        private <T> T internalRead(Class<T> type, Class elementType, JsonValue jsonData, Class keyType){', '            if(type != null){', '                if(classParsers.containsKey(type)){', '                    try{', '                        return (T)classParsers.get(type).parse(type, jsonData);', '                    }catch(Exception e){', '                        if(e instanceof RuntimeException rt){', '                            throw rt;', '                        }', '                        throw new RuntimeException(e);', '                    }', '                }', '                if((type == int.class || type == Integer.class) && jsonData.isArray()){', '                    int value = 0;', '                    for(var str : jsonData){', '                        if(!str.isString()) throw new SerializationException("Integer bitfield values must all be strings. Found: " + str);', '                        String field = str.asString();', '                        value |= Reflect.<Integer>get(Env.class, field);', '                    }', '                    return (T)(Integer)value;', '                }', '                if(type == ItemStack.class && jsonData.isString() && jsonData.asString().contains("/")){', '                    String[] split = jsonData.asString().split("/");', '                    return (T)fromJson(ItemStack.class, "{item: " + split[0] + ", amount: " + split[1] + "}");', '                }', '                if(type == PayloadStack.class && jsonData.isString() && jsonData.asString().contains("/")){', '                    String[] split = jsonData.asString().split("/");', '                    int number = Strings.parseInt(split[1], 1);', '                    UnlockableContent cont = content.unit(split[0]) == null ? content.block(split[0]) : content.unit(split[0]);', '                    return (T)new PayloadStack(cont == null ? Blocks.router : cont, number);', '                }', '                if(jsonData.isString() && jsonData.asString().contains("/")){', '                    String[] split = jsonData.asString().split("/");', '                    if(type == LiquidStack.class){', '                        return (T)fromJson(LiquidStack.class, "{liquid: " + split[0] + ", amount: " + split[1] + "}");', '                    }else if(type == ConsumeLiquid.class){', '                        return (T)fromJson(ConsumeLiquid.class, "{liquid: " + split[0] + ", amount: " + split[1] + "}");', '                    }', '                }', '                if(type == Rect.class && jsonData.isArray() && jsonData.size == 4){', '                    return (T)new Rect(jsonData.get(0).asFloat(), jsonData.get(1).asFloat(), jsonData.get(2).asFloat(), jsonData.get(3).asFloat());', '                }', '                if(type == UnlockableContent.class){', '                    for(ContentType c : typesToSearch){', '                        T found = (T)locate(c, jsonData.asString());', '                        if(found != null){', '                            return found;', '                        }', '                    }', '                    throw new IllegalArgumentException("\\"" + jsonData.name + "\\": No content found with name \'" + jsonData.asString() + "\'.");', '                }', '                if(Content.class.isAssignableFrom(type)){', '                    ContentType ctype = contentTypes.getThrow(type, () -> new IllegalArgumentException("No content type for class: " + type.getSimpleName()));', '                    String prefix = currentMod != null ? currentMod.name + "-" : "";', '                    T one = (T)Vars.content.getByName(ctype, prefix + jsonData.asString());', '                    if(one != null) return one;', '                    T two = (T)Vars.content.getByName(ctype, jsonData.asString());', '                    if(two != null) return two;', '                    throw new IllegalArgumentException((jsonData.name == null ? "" : "\\"" + jsonData.name + "\\": ") + "No " + ctype + " found with name \'" + jsonData.asString() + "\'.\\nMake sure \'" + jsonData.asString() + "\' is spelled correctly, and that it really exists!\\nThis may also occur because its file failed to parse.");', '                }', '            }', '            return super.readValue(type, elementType, jsonData, keyType);', '        }']

INPUT_SYMBOLS = ['source_content_parser_internal_read_state_input.type_name', 'source_content_parser_internal_read_state_input.element_type_name', 'source_content_parser_internal_read_state_input.key_type_name', 'source_content_parser_internal_read_state_input.json_is_array', 'source_content_parser_internal_read_state_input.json_is_string', 'source_content_parser_internal_read_state_input.json_string', 'source_content_parser_internal_read_state_input.json_name', 'source_content_parser_internal_read_state_input.json_size', 'source_content_parser_internal_read_state_input.json_children', 'source_content_parser_internal_read_state_input.json_floats', 'source_content_parser_internal_read_state_input.has_class_parser', 'source_content_parser_internal_read_state_input.class_parser_result', 'source_content_parser_internal_read_state_input.class_parser_error', 'source_content_parser_internal_read_state_input.env_values', 'source_content_parser_internal_read_state_input.from_json_result', 'source_content_parser_internal_read_state_input.payload_unit', 'source_content_parser_internal_read_state_input.payload_block', 'source_content_parser_internal_read_state_input.locate_results', 'source_content_parser_internal_read_state_input.is_content_assignable', 'source_content_parser_internal_read_state_input.content_type', 'source_content_parser_internal_read_state_input.type_simple_name', 'source_content_parser_internal_read_state_input.current_mod_name', 'source_content_parser_internal_read_state_input.content_by_name', 'source_content_parser_internal_read_state_input.super_result', 'source_content_parser_internal_read_state_result.result', 'source_content_parser_internal_read_state_result.branch', 'source_content_parser_internal_read_state_result.throws', 'source_content_parser_internal_read_state_result.error_kind', 'source_content_parser_internal_read_state_result.error_message', 'source_content_parser_internal_read_state_result.ops', 'source_content_parser_internal_read_state_result.payload_block_checked', 'source_content_parser_internal_read_state_result.array_checked', 'source_content_parser_internal_read_state_result.string_checked']


class C08ContentParserInternalReadTests(unittest.TestCase):
    def test_c08_content_parser_internal_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2851']['java_method'], 'ContentParser.internalRead(Class<T>,Class,JsonValue,Class)')
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2851']['source_symbols'])
        self.assertEqual(ledger['N2851']['godot_owner'], 'SourceContentParserState.source_content_parser_internal_read_state')
        self.assertEqual(ledger['N2851']['runtime_proof'], '/root/C08ContentParserInternalReadProof')
        for name in ['test_c08_content_parser_internal_read_registration', 'test_all_c08_content_parser_internal_read_input_evidence_is_exact', 'test_content_parser_internal_read_state', 'test_reference_graph_and_actual_c08_content_parser_internal_read']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2851']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_internal_read_state'))
        self.assertTrue(ledger['N2851']['deferred_exprs'])

    def test_all_c08_content_parser_internal_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_internal_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2851']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_internal_read_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_read_value_state('), state_text.index('static func source_content_parser_internal_read_state('))
        self.assertLess(state_text.index('static func source_content_parser_internal_read_state('), state_text.index('static func source_content_parser_read_block_consumers_state('))
        self.assertIn('static func source_content_parser_internal_read_state(type_name: Variant, element_type_name: Variant, key_type_name: Variant, json_is_array: bool, json_is_string: bool, json_string: String, json_name: Variant, json_size: int, json_children: Array, json_floats: Array, has_class_parser: bool, class_parser_result: Variant, class_parser_error: Variant, env_values: Dictionary, from_json_result: Variant, payload_unit: Variant, payload_block: Variant, locate_results: Dictionary, is_content_assignable: bool, content_type: Variant, type_simple_name: String, current_mod_name: Variant, content_by_name: Dictionary, super_result: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_internal_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserInternalReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_INTERNAL_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
