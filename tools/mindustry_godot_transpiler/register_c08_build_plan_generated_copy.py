"""Register actual generated BuildPlan receiver/default/copy binding of N3000.

Canonical helper contracts/schemas remain unchanged. Generated properties are
the persistent authority; helper Dictionaries are temporary transport only.
"""
import json
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from mindustry_port.emitter import _build_plan_receiver_lines
from mindustry_port.java_ast import parse_java_file

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
GENERATED = GODOT / 'src/generated'
JAVA = 'core/src/mindustry/entities/units/BuildPlan.java'
OWNER = 'SourceBuildPlanState.source_build_plan_copy_state'
PROOF = '/root/C08BuildPlanGeneratedCopyProof'
FIELDS = ['x', 'y', 'rotation', 'block', 'breaking', 'config', 'progress', 'initialized', 'stuck', 'cachedValid', 'worldContext', 'animScale']
DEFAULTS = dict(zip(FIELDS, [0, 0, 0, None, False, None, 0.0, False, False, False, True, 0.0]))
TESTS = ['test_complete_pinned_regeneration_matches_checked_in', 'test_generated_receiver_has_source_named_storage', 'test_copy_route_and_signature_guards', 'test_changed_source_initialization_or_copy_is_rejected', 'test_generated_registration_reuses_n3000', 'test_reference_graph_and_actual_generated_receiver_copy']


def preserve_serialization(path, original):
    before = json.loads(original)
    after = json.loads(path.read_text(encoding='utf8'))
    root = 'slices' if path.stem == 'source_slice_ledger' else 'symbols'
    assert {k: v for k, v in before.items() if k != root} == {k: v for k, v in after.items() if k != root}
    assert all(after[root].get(k) == value for k, value in before[root].items())
    additions = {k: value for k, value in after[root].items() if k not in before[root]}
    if not additions:
        path.write_text(original, encoding='utf8')
        return
    end = original.rfind('\n  },')
    assert end > 0
    extra = json.dumps(additions, ensure_ascii=False, indent=2)[2:-2]
    merged = original[:end] + ',\n' + '\n'.join('  ' + line for line in extra.splitlines()) + original[end:]
    assert json.loads(merged) == after
    path.write_text(merged, encoding='utf8')


def main():
    # The emitter validates exact fields, initializer expressions, empty
    # constructor and ordered copy body against the real pinned source.
    source_root = ROOT / 'mindustry-upstream/core/src'
    selected = parse_java_file(ROOT / 'mindustry-upstream' / JAVA, source_root)
    selected['_source_text'] = (ROOT / 'mindustry-upstream' / JAVA).read_text(encoding='utf8')
    entry = next(item for item in selected['types'] if item['name'] == 'BuildPlan')
    assert _build_plan_receiver_lines(selected, entry)
    paths = [GENERATED / (name + '.json') for name in ['source_slice_ledger', 'source_symbol_registry']]
    originals = {path: path.read_text(encoding='utf8') for path in paths}
    ledger = json.loads(originals[paths[0]])['slices']
    registry = json.loads(originals[paths[1]])['symbols']
    assert ledger['N3000']['java_method'] == 'BuildPlan.samePos(BuildPlan other)/BuildPlan.copy()'
    symbols = {}
    for name in FIELDS:
        canonical = 'source_build_plan_frame.' + name
        old = registry[canonical]
        symbol = canonical + '.generated_receiver'
        symbols[symbol] = dict(status='source-backed', source_slice='N3009', godot_owner=OWNER, godot_symbol=symbol, generated_owner='BuildPlan.' + name, generated_field_type={'block': 'Variant', 'config': 'Variant'}.get(name, 'int' if name in ('x', 'y', 'rotation') else 'float' if name in ('progress', 'animScale') else 'bool'), generated_initial_value=DEFAULTS[name], canonical_symbol=canonical, canonical_schema='source_build_plan_frame', java_source=JAVA, java_expr=old['java_expr'], tests=TESTS, runtime_proof=PROOF, rule='Actual source-named generated receiver property. Fresh Java zero/null/false initialization, except explicit worldContext=true and animScale=0f; once per allocation. Existing N3000 frame is transport, not a second persistent authority. No parameterized constructor dispatch claimed.')
        symbols[symbol]['java_method'] = 'BuildPlan()'
    symbol = 'source_build_plan_copy.generated_delegate'
    symbols[symbol] = dict(status='source-backed', source_slice='N3009', godot_owner=OWNER, godot_symbol=symbol, generated_owner='BuildPlan.java_method_copy_6', generated_return_type='BuildPlan', java_source=JAVA, java_method='BuildPlan.copy()', java_expr='BuildPlan copy = new BuildPlan();', tests=TESTS, runtime_proof=PROOF, rule='Zeroarg generated receiver binding reuses N3000 via a temporary twelve-field snapshot. Explicit base-script allocation models new BuildPlan(), including subclass calls; exactly nine assignments preserve block/config references. No set/planRotation/parameterized constructor invocation; omitted fields retain new defaults. No duplicate source-method credit.')
    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.upsert_source_slice(GODOT, 'N3009', dict(status='done', java_source=JAVA, java_class='mindustry.entities.units.BuildPlan', java_method='BuildPlan.copy()', godot_owner=OWNER, generated_owner='BuildPlan.java_method_copy_6', generated_return_type='BuildPlan', generated_fields=FIELDS, generated_defaults=DEFAULTS, canonical_state_schema='source_build_plan_frame', integration_of='N3000', source_method_credit=0, exact_exprs=['public int x, y, rotation;', 'public @Nullable Block block;', 'public boolean breaking;', 'public Object config;', 'public float progress;', 'public boolean initialized, stuck, cachedValid;', 'public boolean worldContext = true;', 'public float animScale = 0f;', 'public BuildPlan(){', 'public BuildPlan copy(){', 'BuildPlan copy = new BuildPlan();'] + ['copy.' + name + ' = ' + name + ';' for name in ['x', 'y', 'rotation', 'block', 'breaking', 'config', 'progress', 'initialized', 'animScale']] + ['return copy;'], source_symbols=list(symbols), tests=TESTS, runtime_proof=PROOF, rule='Regeneration-safe actual receiver/default allocation and generated copy integration of N3000, not new source-method credit. Twelve source properties are persistent authority. Empty constructor follows Java field initialization; generated copy returns a fresh base BuildPlan object, not a Dictionary frame.', deferred_exprs=['samePos(null) source-faithful exception/control-flow transport remains unresolved; samePos generated stub remains unchanged, no invented nonnull precondition.', 'set and all parameterized constructor overloads remain unchanged; real Block receiver/planRotation and world/tile lifecycle dependencies belong to their existing owners.', 'Live callers, inherited Position/QuadTreeObject integration, bounds, pointConfig and the rest of BuildPlan remain open. This is not whole-class or gameplay completion.', 'Only the complete pinned BuildPlan class is selectively regenerated. Existing helper API/schema owners remain N3000; generated object boundary is separately registered, without fake Object helper contracts.', 'Actual Linux OR Windows passing evidence suffices; no mandatory second-platform rerun.']))
    manifest = json.loads((GENERATED / 'source_ssot_modules.json').read_text(encoding='utf8'))
    for name, module in manifest['modules'].items():
        if module.get('canonical_module') in ('registry', 'slice_ledger'):
            source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))
    for path, original in originals.items():
        preserve_serialization(path, original)


if __name__ == '__main__':
    main()
