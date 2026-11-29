"""Register SpawnGroup.copy() (N2498).

SpawnGroup.copy() (SpawnGroup.java:173-179) is one slice
(batch C8 slot 1):
    public SpawnGroup copy(){
        try{
            return (SpawnGroup)clone();
        }catch(CloneNotSupportedException how){
            throw new RuntimeException("If you see this, what did you even do?", how);
        }
    }
Object.clone() on a class that implements Cloneable
(SpawnGroup.java:22) is a SHALLOW copy: all 14 fields are
copied, but the reference fields (type, effect, items,
payloads, team) are SHARED with the original, not
deep-copied. GD builds a fresh top-level Dictionary from
the same nested values, which is exactly that -- a new
Dictionary whose nested items Dictionary and payloads
Array are the same references. The catch branch is dead
code in practice (the class implements Cloneable, so
clone() never throws) -- it is recorded in deferred, not
ported as behavior. Copy is the only slice that moves
spawn (:44), payloads (:46) and team (:52): toString
(N2492) does not print them and equals (N2457) /
hashCode (N2496) do not compare/hash them, but clone
copies them. Missing keys are filled from this file's
SPAWN_GROUP_*_DEFAULT constants (the N2457/N2496
missing-key model), so the copy always carries all 14
fields. One GD function on the existing file
SourceWaveSpawnRuntimeState.gd (home of the earlier
SpawnGroup slices), placed BETWEEN
source_spawn_group_to_string_state and
source_spawn_group_equals_state because copy() (:173-179)
comes after toString() (:159-172) and before
equals(Object) (:181-190) in SpawnGroup.java. NOT a
twin-register: the distinctive body literals are 0-hit
in ledger exact_exprs (main-thread verified). One slice
source: SpawnGroup.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
SPAWN_GROUP = 'core/src/mindustry/game/SpawnGroup.java'
PROOF = '/root/C07SpawnGroupCopyProof'
COPY_OWNER = 'SourceWaveSpawnRuntimeState.source_spawn_group_copy_state'
TESTS = ['test_c07_spawn_group_copy_registration', 'test_all_c07_spawn_group_copy_input_evidence_is_exact', 'test_spawn_group_copy_state', 'test_reference_graph_and_actual_c07_spawn_group_copy']
# The 1 slice source the N2498 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/game/SpawnGroup.java',
]
EXACT_EXPRS = [
    '    public SpawnGroup copy(){',
    '            return (SpawnGroup)clone();',
    '            throw new RuntimeException("If you see this, what did you even do?", how);',
]
JAVA_METHOD = 'SpawnGroup.copy()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'SpawnGroup.read(Json, JsonValue) / write(Json) (SpawnGroup.java:112-155, JSON serialization with content lookup) are NOT in this slice: serialization belongs to later slices; copy is a pure in-memory shallow clone.',
    'The catch branch of copy() (SpawnGroup.java:176-177, `throw new RuntimeException("If you see this, what did you even do?", how);`) is dead code in practice: SpawnGroup implements Cloneable (SpawnGroup.java:22), so clone() never throws CloneNotSupportedException -- the throw is recorded here, not ported as behavior.',
    'The uncompared/unhashed fields spawn (:44), payloads (:46) and team (:52) ARE copied here even though equals (N2457) does not compare them and hashCode (N2496) does not hash them: clone() copies all 14 fields, and this slice is the only one that moves those three.',
    'The copy is SHALLOW: the nested items Dictionary and payloads Array are the same references as the original\'s -- mutating them through the copy mutates the original, exactly as Java clone() shares reference fields. A deep copy would be wrong here; the proof pins the sharing.',
    'SpawnGroup.copy() Windows Godot proof -- debt in GOAL.md section 5: the N2498 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=SPAWN_GROUP, **extra):
        return backed(typ, source, expr, rule, **extra)

    copy_inputs = {
        'group': a('Dictionary', 'public class SpawnGroup implements JsonSerializable, Cloneable', 'The SpawnGroup being copied (SpawnGroup.java:22, `public class SpawnGroup implements JsonSerializable, Cloneable`): a Dictionary with the 14 fields type, end, begin, spacing, max, unitScaling, shields, shieldScaling, unitAmount, spawn, payloads, effect, items (the N2457 Dictionary model, camelCase keys unitScaling/unitAmount, items as {"item": <name>, "amount": <int>} or null) -- missing keys fall back to this file\'s SPAWN_GROUP_*_DEFAULT constants, exactly as equals/hashCode do.'),
    }
    copy_outputs = {
        'copy': a('Dictionary', '            return (SpawnGroup)clone();', 'The shallow copy of the group (SpawnGroup.java:175, `return (SpawnGroup)clone();`): a fresh top-level Dictionary carrying all 14 fields, with the nested items Dictionary and payloads Array shared by reference with the original, exactly as Java clone() shares reference fields; spawn/payloads/team are copied even though equals/hashCode ignore them.'),
    }
    return copy_inputs, copy_outputs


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
    copy_inputs, copy_outputs = definitions()

    entries = [
        ('N2498', COPY_OWNER, 'source_spawn_group_copy_state', SPAWN_GROUP, 'mindustry.game.SpawnGroup', JAVA_METHOD, copy_inputs, copy_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SpawnGroup.copy() state from SpawnGroup.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SpawnGroup.copy() state from SpawnGroup.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2498'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2498', dict(status='done', java_source=SPAWN_GROUP, java_class='mindustry.game.SpawnGroup', java_method=JAVA_METHOD, godot_owner=COPY_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2498'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
