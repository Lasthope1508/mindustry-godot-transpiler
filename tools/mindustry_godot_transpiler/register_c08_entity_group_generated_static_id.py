"""N3011 generated actual class-static binding reuses N3006; zero method credit.

The private Java field is inspectable as a GDScript transport adaptation, not
a new Java public API. One base-class property owns the live generated counter;
temporary helper frames are never retained. Constructors and live callers open.
"""
import json
from pathlib import Path
from mindustry_port import source_ssot, source_symbols
from mindustry_port.emitter import _entity_group_static_receiver_lines
from mindustry_port.java_ast import parse_java_file
from register_c08_build_plan_generated_copy import preserve_serialization

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
GENERATED = GODOT / 'src/generated'
JAVA = 'core/src/mindustry/entities/EntityGroup.java'
NEXT = 'SourceEntityGroupState.source_entity_group_next_id_state'
CHECK = 'SourceEntityGroupState.source_entity_group_check_next_id_state'
PROOF = '/root/C08EntityGroupGeneratedStaticIdProof'
TESTS = ['test_pinned_regeneration_is_deterministic_and_matches_checked_in', 'test_actual_class_static_authority_and_typed_entrypoints', 'test_unrelated_metadata_and_instance_stubs_are_preserved', 'test_source_drift_is_rejected_before_emission', 'test_comments_whitespace_and_exact_path_class_selection', 'test_generated_registration_reuses_n3006_without_extra_method_credit', 'test_reference_graph_and_actual_generated_static_id']


def main():
    source = ROOT / 'mindustry-upstream' / JAVA
    parsed = parse_java_file(source, ROOT / 'mindustry-upstream/core/src')
    parsed['_source_text'] = source.read_text(encoding='utf8')
    assert _entity_group_static_receiver_lines(parsed, parsed['types'][0])
    paths = [GENERATED / (n + '.json') for n in ['source_symbol_registry', 'source_slice_ledger']]
    originals = {p: p.read_text(encoding='utf8') for p in paths}
    registry = json.loads(originals[paths[0]])['symbols']
    field = registry['source_entity_group_static_frame.lastId']
    symbol = 'source_entity_group_static_frame.lastId.generated_static'
    symbols = {symbol: dict(status='source-backed', source_slice='N3011', godot_owner=NEXT, godot_symbol=symbol, java_source=JAVA, java_method=field['java_method'], java_expr='private static int lastId = 0;', generated_owner='EntityGroup.lastId', generated_static=True, generated_field_type='int', generated_initial_value=0, canonical_symbol='source_entity_group_static_frame.lastId', tests=TESTS, runtime_proof=PROOF, rule='One actual base-script static counter initialized once per loaded class lifetime. Private Java field visibility adaptation, not new public Java API. No per-instance/per-generic/per-derived state or persistent Dictionary authority.')}
    for name, owner, java_method, expr, generated, returns in [
        ('source_entity_group_next_id.generated_delegate', NEXT, 'EntityGroup.nextId()', 'return lastId++;', 'EntityGroup.java_method_nextId_0', 'int'),
        ('source_entity_group_check_next_id.generated_delegate', CHECK, 'EntityGroup.checkNextId(int id)', 'lastId = Math.max(lastId, id + 1);', 'EntityGroup.java_method_checkNextId_1', 'void'),
    ]:
        symbols[name] = dict(status='source-backed', source_slice='N3011', godot_owner=owner, godot_symbol=name, java_source=JAVA, java_method=java_method, java_expr=expr, generated_owner=generated, generated_static=True, generated_return_type=returns, integration_of='N3006', tests=TESTS, runtime_proof=PROOF, rule='Typed static entrypoint snapshots actual BASE-script lastId into temporary N3006 transport, calls unchanged canonical helper, writes back to same base class. No caller frame argument, no copied arithmetic or fabricated defaults; zero new source-method credit.')
    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.upsert_source_slice(GODOT, 'N3011', dict(status='done', java_source=JAVA, java_class='mindustry.entities.EntityGroup', java_method='EntityGroup.nextId()/EntityGroup.checkNextId(int id)', godot_owner=NEXT, generated_owners=['EntityGroup.java_method_nextId_0', 'EntityGroup.java_method_checkNextId_1'], generated_fields=['lastId'], generated_static=True, integration_of='N3006', source_method_credit=0, exact_exprs=['private static int lastId = 0;', 'public static int nextId(){', 'if(lastId >= Integer.MAX_VALUE - 2) lastId = 0;', 'return lastId++;', 'public static void checkNextId(int id){', 'lastId = Math.max(lastId, id + 1);'], source_symbols=list(symbols), tests=TESTS, runtime_proof=PROOF, rule='Regeneration-safe actual class-static ID counter and typed primitive/void generated binding of existing N3006. Full pinned token guard; no duplicate arithmetic/method credits.', deferred_exprs=['N3006 historical generated-static deferral superseded only for lastId/nextId/checkNextId; canonical helpers, contracts and schemas remain unchanged.', 'Source private lastId is inspectable in GDScript solely for representation/proof setup, not a new Java public API. No synchronization/global uniqueness guarantee; source counter resets/reuses IDs.', 'Source-valid signed32 id/counter inputs. N3006 wraps id+1 before maxi; generated wrapper does not normalize arbitrary out-of-domain int64 inputs.', 'EntityGroup 3/4-argument constructors and instance Seq/IntMap/QuadTree/indexer state, N3004/N3005 generated instance accessors, EntityComp/N1899/live callbacks remain open. No .new() constructor proof.', 'Actual base-script resource owns lastId even through derived inherited static access; temporary Dictionary frames are transport only. No per-instance/per-generic/per-derived counter and no reload-persistence claim.', 'Actual Linux OR Windows passing native proof suffices; no duplicate second-platform debt.']))
    manifest = json.loads((GENERATED / 'source_ssot_modules.json').read_text(encoding='utf8'))
    for name, module in manifest['modules'].items():
        if module.get('canonical_module') in ('registry', 'slice_ledger'):
            source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))
    for path, original in originals.items():
        preserve_serialization(path, original)


if __name__ == '__main__':
    main()
