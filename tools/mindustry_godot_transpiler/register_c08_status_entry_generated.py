"""N3010: actual generated StatusEntry allocation/set integration of N3002.

Existing setter implementation, frame/API/schema ownership stays N3002.
No Java constructor is declared, invented or credited. Existing opaque effect
reference and Java-binary32 input domain remain the canonical boundary.
"""
import json
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from mindustry_port.emitter import _status_entry_receiver_lines
from mindustry_port.java_ast import parse_java_file
from register_c08_build_plan_generated_copy import preserve_serialization

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
GENERATED = GODOT / 'src/generated'
JAVA = 'core/src/mindustry/entities/units/StatusEntry.java'
OWNER = 'SourceStatusEntryState.source_status_entry_set_state'
PROOF = '/root/C08StatusEntryGeneratedProof'
FIELDS = ['effect', 'time', 'damageTime', 'damageMultiplier', 'healthMultiplier', 'speedMultiplier', 'reloadMultiplier', 'buildSpeedMultiplier', 'dragMultiplier', 'armorOverride']
DEFAULTS = dict(zip(FIELDS, [None, 0.0, 0.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, -1.0]))
TESTS = ['test_pinned_regeneration_is_deterministic_and_matches_checked_in', 'test_actual_properties_and_implicit_allocation', 'test_source_drift_is_rejected_before_emission', 'test_comments_and_whitespace_preserve_binding', 'test_route_matches_exact_class_and_signature', 'test_registration_reuses_n3002_without_new_method_credit', 'test_reference_graph_and_actual_generated_status_entry']


def main():
    source = ROOT / 'mindustry-upstream' / JAVA
    parsed = parse_java_file(source, ROOT / 'mindustry-upstream/core/src')
    parsed['_source_text'] = source.read_text(encoding='utf8')
    assert _status_entry_receiver_lines(parsed, parsed['types'][0])
    paths = [GENERATED / (name + '.json') for name in ('source_slice_ledger', 'source_symbol_registry')]
    originals = {path: path.read_text(encoding='utf8') for path in paths}
    ledger = json.loads(originals[paths[0]])['slices']
    registry = json.loads(originals[paths[1]])['symbols']
    assert ledger['N3002']['java_method'] == 'StatusEntry.set(StatusEffect effect, float time)'
    symbols = {}
    for name in FIELDS:
        canonical = 'source_status_entry_frame.' + name
        old = registry[canonical]
        symbol = canonical + '.generated_receiver'
        symbols[symbol] = dict(status='source-backed', source_slice='N3010', godot_owner=OWNER, godot_symbol=symbol, generated_owner='StatusEntry.' + name, generated_field_type='Variant' if name == 'effect' else 'float', generated_initial_value=DEFAULTS[name], canonical_symbol=canonical, canonical_schema='source_status_entry_frame', java_source=JAVA, java_expr=old['java_expr'], tests=TESTS, runtime_proof=PROOF, rule='Actual instance property initialized once per Java allocation. Uninitialized reference/float declarations imply null/positive-zero via Java defaults; six explicit1f initializers and armorOverride=-1f are source-backed. No fake constructor or setter reset. Existing N3002 frame is temporary transport only.')
        symbols[symbol]['java_method'] = old['java_method']
    symbol = 'source_status_entry_set.generated_delegate'
    symbols[symbol] = dict(status='source-backed', source_slice='N3010', godot_owner=OWNER, godot_symbol=symbol, generated_owner='StatusEntry.java_method_set_0', generated_return_type='StatusEntry', java_source=JAVA, java_method='StatusEntry.set(StatusEffect effect, float time)', java_expr='return this;', tests=TESTS, runtime_proof=PROOF, rule='Actual generated object snapshots ten fields into N3002 transport, applies only effect/time and returns exact self, including subclasses. Two required ABI arguments, existing nullable opaque effect and Java-float-representable time domain; no narrowing of arbitrary Godot doubles claimed. Zero new source-method credit.')
    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.upsert_source_slice(GODOT, 'N3010', dict(status='done', java_source=JAVA, java_class='mindustry.entities.units.StatusEntry', java_method='StatusEntry.set(StatusEffect effect, float time)', godot_owner=OWNER, generated_owner='StatusEntry.java_method_set_0', generated_return_type='StatusEntry', generated_fields=FIELDS, generated_defaults=DEFAULTS, canonical_state_schema='source_status_entry_frame', integration_of='N3002', source_method_credit=0, exact_exprs=['public class StatusEntry{', 'public StatusEffect effect;', 'public float time;', 'public float damageTime;', 'public float damageMultiplier = 1f, healthMultiplier = 1f, speedMultiplier = 1f, reloadMultiplier = 1f, buildSpeedMultiplier = 1f, dragMultiplier = 1f, armorOverride = -1f;', 'public StatusEntry set(StatusEffect effect, float time){', 'this.effect = effect;', 'this.time = time;', 'return this;'], source_symbols=list(symbols), tests=TESTS, runtime_proof=PROOF, rule='Regeneration-safe actual generated receiver/default allocation and return-self setter binding reusing unchanged N3002. Source declares no constructor: JAVA_CONSTRUCTORS remains empty; no fake constructor wrapper. Zero duplicate method credit.', deferred_exprs=['This integration supersedes N3002 historical generated-null/allocation deferral only; its canonical helper/API/schema and historical evidence remain unchanged.', 'Full StatusEffect constructors/catalog, StatusComp/Pools obtain/free/reset, transition/apply callbacks, expiry/damage ticking, serialization and live game status collections remain open.', 'Effect is an opaque nullable existing reference. Proof does not claim faithful construction of StatusEffect. Input time is in the source-valid Java binary32 domain; NaN/infinities/signed zero are preserved, not normalized.', 'No gameplay/VM family or PortGame changes; no full-class lifecycle or gameplay completion claim. Actual Linux OR Windows PASS suffices without second-platform debt.']))
    manifest = json.loads((GENERATED / 'source_ssot_modules.json').read_text(encoding='utf8'))
    for name, module in manifest['modules'].items():
        if module.get('canonical_module') in ('registry', 'slice_ledger'):
            source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))
    for path, original in originals.items():
        preserve_serialization(path, original)


if __name__ == '__main__':
    main()
