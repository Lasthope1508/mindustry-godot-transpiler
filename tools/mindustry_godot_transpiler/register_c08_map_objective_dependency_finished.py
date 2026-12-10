"""Register MapObjectives.MapObjective.dependencyFinished() (N2658, bundled).

MapObjectives.MapObjective.dependencyFinished() (MapObjectives.java:217-225)
is one of the six bundled game/objectives methods
of N2658 (batch C8-36 SLOT-B7, Tier B,
canonical-only):
    public final boolean dependencyFinished(){
        if(depFinished) return true;

        for(var parent : parents){
            if(!parent.isCompleted()) return false;
        }

        return depFinished = true;
    }
on `public static abstract class MapObjective`
(MapObjectives.java:180). Pure predicate over
precomputed parent completion + memo flag
depFinished -- the memo write is NOT modeled.
Frame: the frame hands the memo flag plus the
per-parent completion flags. GD home:
SourceMapObjectivesState.gd (canonical-only --
game/ has no "/type/" in java_source).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD ee5a852c (2026-12-10)
that the java_method is 0-hit in the ledger
(whitespace-normalized, `(` terminator),
the decl+return pair is 0-hit in every slice's
exact_exprs, the registry has 0
`source_map_objectives_map_objective_dependency_finished_state`
symbols and the GD symbol is 0-hit before this
slice.

Bundled-slice note: this script registers ONLY
MapObjectives.MapObjective.dependencyFinished().
The other five methods of the bundle have their
own register scripts and merge into the SAME
N2658 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ",
the N1800/N2585 precedent); the merge is
idempotent and order preserving, so the scripts
run in bundle order and any single run leaves
the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/MapObjectives.java'
PROOF = '/root/C08MapObjectiveDependencyFinishedProof'
OWNER = 'SourceMapObjectivesState.source_map_objectives_map_objective_dependency_finished_state'
TESTS = ['test_c08_map_objective_dependency_finished_registration', 'test_all_c08_map_objective_dependency_finished_input_evidence_is_exact', 'test_map_objective_dependency_finished_state', 'test_reference_graph_and_actual_c08_map_objective_dependency_finished']
# The slice sources the N2658 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/game/MapObjectives.java',
]
DECL = '        public final boolean dependencyFinished(){'
FORMULA = '            return depFinished = true;'
EXACT_EXPRS = ['        public final boolean dependencyFinished(){', '            if(depFinished) return true;', '            for(var parent : parents){', '                if(!parent.isCompleted()) return false;', '            return depFinished = true;', '    public static abstract class MapObjective implements Serializable{']
JAVA_METHOD = 'MapObjectives.MapObjective.dependencyFinished()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'MapObjectives.MapObjective.dependencyFinished() Windows Godot proof -- debt in GOAL.md section 5: the N2658 proof runs headless on Linux here and waits for a Windows Godot run.',
    'MapObjectives.MapObjective.dependencyFinished() is CLEAN, verified by the main thread (2026-12-10, HEAD ee5a852c): java_method 0-hit (whitespace-normalized, `(` terminator), the decl+return pair 0-hit in ledger exact_exprs, the registry has 0 `source_map_objectives_map_objective_dependency_finished_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed.',
    'Frame (C8-30 SLOT-B7): The frame supplies the memo flag depFinished plus the per-parent completion flags; GD short-circuits true on the memo flag and otherwise requires every parent completed.',
    'Bundled-slice note: this script registers ONLY MapObjectives.MapObjective.dependencyFinished(). The other five game/objectives methods of the N2658 bundle have their own register scripts and merge into the SAME N2658 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Memo write NOT modeled: the Java `return depFinished = true;` mutates the objective; GD is stateless and returns the predicate value only, like the qualified() frame in N2636 which already takes dependencyFinished precomputed.',
]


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
        'dep_finished': a('boolean', '            if(depFinished) return true;', 'The memo flag depFinished (MapObjectives.java:218), precomputed.'),
        'parents_completed': a('Array', '            for(var parent : parents){', 'The per-parent isCompleted() flags (MapObjectives.java:220-221), precomputed, in parent order.'),
    }
    method_outputs = {
        'finished': a('boolean', FORMULA, 'Whether the objective can execute (MapObjectives.java:224): true when the memo flag is set or every parent is completed.')
    }
    return method_inputs, method_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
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
        ('N2658', OWNER, 'source_map_objectives_map_objective_dependency_finished_state', JAVA_FILE, 'mindustry.game.MapObjectives.MapObjective', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MapObjectives.MapObjective.dependencyFinished() state from MapObjectives.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MapObjectives.MapObjective.dependencyFinished() state from MapObjectives.java.'))
        all_names.extend(names)

    # The N2658 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2658', {})
    source_symbols.upsert_source_slice(GODOT, 'N2658', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.MapObjectives.MapObjective'),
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
