import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserReadBlockConsumersProof.gd'

PROOF_KEYS = ['rbc_item_and_power', 'rbc_remove_all_and_typed', 'rbc_remove_unknown_warns', 'rbc_items_branches', 'rbc_boost_variants', 'rbc_power_branches', 'rbc_unknown_throws_partial', 'rbc_removed_consumes']

EXPECTED_EXPRS = ['    public void readBlockConsumers(Block block, JsonValue value){', '        for(JsonValue child : value){', '            switch(child.name){', '                case "remove" -> {', '                    String[] values = child.isString() ? new String[]{child.asString()} : child.asStringArray();', '                    for(String type : values){', '                        if(type.equals("all")){', '                            block.removeConsumers(b -> true);', '                            Class<?> consumeType = resolve("Consume" + Strings.capitalize(type), Consume.class);', '                            if(consumeType != Consume.class){', '                                block.removeConsumers(b -> consumeType.isAssignableFrom(b.getClass()));', '                                warn("Unknown consumer type \'@\' (Class: @) in consume: remove.", type, "Consume" + Strings.capitalize(type));', '                case "item" -> block.consumeItem(find(ContentType.item, child.asString()));', '                case "itemCharged" -> block.consume((Consume)parser.readValue(ConsumeItemCharged.class, child));', '                case "itemFlammable" -> block.consume((Consume)parser.readValue(ConsumeItemFlammable.class, child));', '                case "itemRadioactive" -> block.consume((Consume)parser.readValue(ConsumeItemRadioactive.class, child));', '                case "itemExplosive" -> block.consume((Consume)parser.readValue(ConsumeItemExplosive.class, child));', '                case "itemList" -> block.consume((Consume)parser.readValue(ConsumeItemList.class, child));', '                case "itemExplode" -> block.consume((Consume)parser.readValue(ConsumeItemExplode.class, child));', '                case "items" -> block.consume(', '                    child.isArray() ? new ConsumeItems(parser.readValue(ItemStack[].class, child)) :', '                    child.isString() ? new ConsumeItems(new ItemStack[]{parser.readValue(ItemStack.class, child)}) :', '                    parser.readValue(ConsumeItems.class, child));', '                case "itemsBoost" -> block.consume(child.isArray() ? new ConsumeItems(parser.readValue(ItemStack[].class, child)) :', '                    parser.readValue(ConsumeItems.class, child)).boost();', '                case "liquidFlammable" -> block.consume((Consume)parser.readValue(ConsumeLiquidFlammable.class, child));', '                case "liquid" -> block.consume((Consume)parser.readValue(ConsumeLiquid.class, child));', '                case "liquids" -> block.consume(', '                    child.isArray() ? new ConsumeLiquids(parser.readValue(LiquidStack[].class, child)) :', '                    parser.readValue(ConsumeLiquids.class, child));', '                case "coolant" -> block.consume((Consume)parser.readValue(ConsumeCoolant.class, child));', '                case "liquidsBoost" -> block.consume(child.isArray() ? new ConsumeLiquids(parser.readValue(LiquidStack[].class, child)) :', '                    parser.readValue(ConsumeLiquids.class, child)).boost();', '                case "power" -> {', '                    if(child.isNumber()){', '                        block.consumePower(child.asFloat());', '                        block.consume((Consume)parser.readValue(ConsumePower.class, child));', '                case "powerBuffered" -> block.consumePowerBuffered(child.asFloat());', '                default -> throw new IllegalArgumentException("Unknown consumption type: \'" + child.name + "\' for block \'" + block.name + "\'.");', '        value.remove("consumes");']

INPUT_SYMBOLS = ['source_content_parser_read_block_consumers_state_input.block_name', 'source_content_parser_read_block_consumers_state_input.children', 'source_content_parser_read_block_consumers_state_result.ops', 'source_content_parser_read_block_consumers_state_result.removed_consumes', 'source_content_parser_read_block_consumers_state_result.throws', 'source_content_parser_read_block_consumers_state_result.error_message']


class C08ContentParserReadBlockConsumersTests(unittest.TestCase):
    def test_c08_content_parser_read_block_consumers_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.readBlockConsumers(Block,JsonValue)', ledger['N2822']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2822']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_read_block_consumers_state', ledger['N2822']['godot_owner'])
        self.assertIn('/root/C08ContentParserReadBlockConsumersProof', ledger['N2822']['runtime_proof'])
        for name in ['test_c08_content_parser_read_block_consumers_registration', 'test_all_c08_content_parser_read_block_consumers_input_evidence_is_exact', 'test_content_parser_read_block_consumers_state', 'test_reference_graph_and_actual_c08_content_parser_read_block_consumers']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2822']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_read_block_consumers_state'))
        self.assertTrue(ledger['N2822']['deferred_exprs'])

    def test_all_c08_content_parser_read_block_consumers_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_read_block_consumers_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2822']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_read_block_consumers_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_read_value_state('), state_text.index('static func source_content_parser_read_block_consumers_state('))
        self.assertLess(state_text.index('static func source_content_parser_read_block_consumers_state('), state_text.index('static func source_content_parser_unit_type_state('))
        self.assertIn('static func source_content_parser_read_block_consumers_state(block_name: String, children: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_read_block_consumers(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserReadBlockConsumersProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_READ_BLOCK_CONSUMERS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
