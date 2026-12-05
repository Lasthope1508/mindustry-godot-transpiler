"""Register generated delegates to N3007, without new source-method credit.

The generated Variant API returns the qualified enum-name String value.
Existing canonical helper Dictionary contracts and schemas remain unchanged.
Generated result shape is explicit in ledger/symbol metadata, following the
generated_owner registration boundary; it is not a canonical API alias.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
PROOF = '/root/C08AiContentTypesGeneratedProof'
ROWS = [('UnitCommand', 'unit_command', 3, 'unitCommand'), ('UnitStance', 'unit_stance', 5, 'unitStance')]
TESTS = ['test_checked_in_wrappers_delegate_to_existing_helpers', 'test_complete_pinned_regeneration_is_deterministic_and_matches_checked_in', 'test_emitter_routes_exact_no_parameter_signatures', 'test_exact_route_guards_preserve_other_paths_classes_and_overloads', 'test_public_emitter_uses_parsed_index_for_minimal_source', 'test_generated_metadata_reuses_n3007_without_new_method_credit', 'test_reference_graph_and_actual_generated_ai_content_types']


def verify():
    missing = []
    for cls, _, _, enum in ROWS:
        source = 'core/src/mindustry/ai/' + cls + '.java'
        text = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf8')
        for expr in ['public ContentType getContentType(){', 'return ContentType.' + enum + ';']:
            if expr not in text:
                missing.append((source, expr))
    for source, expr in missing:
        print('MISSING:', source, expr)
    print(str(4 - len(missing)) + '/4 source expressions present')
    return int(bool(missing))


def main():
    assert verify() == 0
    generated = GODOT / 'src/generated'
    ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf8'))['slices']
    assert ledger['N3007']['java_method'] == 'UnitCommand.getContentType(); UnitStance.getContentType()'
    owners = ['Source' + cls + 'State.source_' + suffix + '_get_content_type_state' for cls, suffix, _, _ in ROWS]
    wrappers = [cls + '.java_method_getContentType_' + str(index) for cls, _, index, _ in ROWS]
    if 'N3008' in ledger:
        assert ledger['N3008']['generated_owner'] == '; '.join(wrappers), 'N3008 already owned'
    symbols = {}
    for cls, suffix, index, enum in ROWS:
        symbol = 'source_' + suffix + '_get_content_type.generated_delegate'
        symbols[symbol] = dict(status='source-backed', source_slice='N3008', godot_owner='Source' + cls + 'State.source_' + suffix + '_get_content_type_state', godot_symbol=symbol, generated_owner=cls + '.java_method_getContentType_' + str(index), generated_return_type='String', java_source='core/src/mindustry/ai/' + cls + '.java', java_method=cls + '.getContentType()', java_expr='return ContentType.' + enum + ';', tests=TESTS, runtime_proof=PROOF, rule='Generated no-parameter entrypoint delegates to the existing N3007 canonical helper and unwraps content_type as the qualified enum-name String. Distinct generated result boundary; no alias to the Dictionary helper API and no new source implementation credit.')
    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.upsert_source_slice(GODOT, 'N3008', dict(status='done', java_source='; '.join('core/src/mindustry/ai/' + cls + '.java' for cls, _, _, _ in ROWS), java_class='mindustry.ai.UnitCommand; mindustry.ai.UnitStance', java_method='UnitCommand.getContentType(); UnitStance.getContentType()', godot_owner='; '.join(owners), generated_owner='; '.join(wrappers), generated_return_type='String', integration_of='N3007', source_method_credit=0, exact_exprs=['public ContentType getContentType(){', 'return ContentType.unitCommand;', 'return ContentType.unitStance;'], source_symbols=list(symbols), tests=TESTS, runtime_proof=PROOF, rule='Generated entrypoint integration of the already owned N3007 source methods; no duplicate source-method completion.', deferred_exprs=['Constructors, receiver fields/defaults, MappableContent inheritance, command/stance lifecycle, loadAll, controllers and live consuming call graph remain open.', 'Generated return value is qualified enum-name String, unwrapped from existing helper content_type transport. Existing Block diagnostic envelope and all canonical Dictionary API contracts/schemas are unchanged; no uniform ContentType dispatch ABI is claimed.', 'Only the two complete pinned Java classes are selectively regenerated from the emitter. Other generated methods remain as before. Exact path/class/ContentType return/zero-parameter guards preserve other paths and overloads.', 'Native Godot proof calls the actual generated wrapper entrypoints with no arguments; actual Linux OR Windows PASS suffices, no mandatory second-platform debt.']))
    manifest = json.loads((generated / 'source_ssot_modules.json').read_text(encoding='utf8'))
    for name, module in manifest['modules'].items():
        if module.get('canonical_module') in ('registry', 'slice_ledger'):
            source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))
    # Preserve refreshed main's Unicode serialization, including old entries.
    for name in ['source_slice_ledger', 'source_symbol_registry']:
        path = generated / (name + '.json')
        value = json.loads(path.read_text(encoding='utf8'))
        path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf8')


if __name__ == '__main__':
    if '--verify' in sys.argv:
        sys.exit(verify())
    main()
