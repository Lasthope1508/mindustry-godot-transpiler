"""Register SpawnGroup.hashCode() (N2496).

SpawnGroup.hashCode() (SpawnGroup.java:193-195) is one slice
(batch C8 slot 2):
    @Override
    public int hashCode(){
        return Arrays.hashCode(new Object[]{type, end, begin, spacing, max, unitScaling, shields, shieldScaling, unitAmount, effect, items});
    }
Java Arrays.hashCode(Object[]) is `result = 1;` then, per
element in exactly the 11-field order above, `result = 31 *
result + (e == null ? 0 : e.hashCode())`, with 32-bit signed
int wraparound on every step. The 8 primitive elements hash
exactly: int is itself; float is Float.hashCode() =
Float.floatToIntBits (NaN canonicalizes to 0x7fc00000,
-0.0f and 0.0f have different bits). The 3 object elements
(type, effect, items) have NO hashCode() override in Java --
UnitType, StatusEffect, ItemStack and Item were all grepped:
only SpawnGroup itself declares hashCode -- so their element
hash is the JVM identity hash, which cannot be recomputed
from a content name. GD therefore takes the three identity
hashes as precomputed inputs (null input = null object = 0
contribution, exactly as Arrays.hashCode does for null).
items is a single @Nullable ItemStack (SpawnGroup.java:50),
NOT an array -- its element hash is items.hashCode() or 0
when null. shields/shieldScaling ARE hashed here although
toString (N2492) does not print them. Upstream wart, kept
as-is: equals (N2457) compares type/effect by content NAME
while hashCode uses identity, so two groups that are equal
per N2457 can still have different hashCodes -- GD ports
the Java behavior, it does not "fix" the contract. The group
itself arrives as the N2457 Dictionary model (camelCase keys
unitScaling/unitAmount, items as {"item": <name>, "amount":
<int>} or null), with missing keys falling back to this
file's SPAWN_GROUP_*_DEFAULT constants, exactly as equals
does. One GD function on the existing file
SourceWaveSpawnRuntimeState.gd (home of the earlier
SpawnGroup slices), placed right AFTER
source_spawn_group_equals_state because hashCode()
(:193-195) comes after equals(Object) (:181-190) in
SpawnGroup.java. NOT a twin-register: the distinctive body
literals are 0-hit in ledger exact_exprs (main-thread
verified). One slice source: SpawnGroup.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
SPAWN_GROUP = 'core/src/mindustry/game/SpawnGroup.java'
PROOF = '/root/C07SpawnGroupHashCodeProof'
HASH_CODE_OWNER = 'SourceWaveSpawnRuntimeState.source_spawn_group_hash_code_state'
TESTS = ['test_c07_spawn_group_hash_code_registration', 'test_all_c07_spawn_group_hash_code_input_evidence_is_exact', 'test_spawn_group_hash_code_state', 'test_reference_graph_and_actual_c07_spawn_group_hash_code']
# The 1 slice source the N2496 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/game/SpawnGroup.java',
]
EXACT_EXPRS = [
    '    public int hashCode(){',
    '        return Arrays.hashCode(new Object[]{type, end, begin, spacing, max, unitScaling, shields, shieldScaling, unitAmount, effect, items});',
]
JAVA_METHOD = 'SpawnGroup.hashCode()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'SpawnGroup.copy() (SpawnGroup.java:173-179, clone-based shallow copy) is NOT in this slice: it belongs to its own slice (backup A of the C8 batch 3); hashCode only reads the 11 listed fields and never clones.',
    'SpawnGroup.read(Json, JsonValue) / write(Json) (SpawnGroup.java:112-155, JSON serialization with content lookup) are NOT in this slice: serialization belongs to later slices; hashCode is a pure in-memory computation.',
    'The unhashed fields spawn (:44), payloads (:46) and team (:52) are deliberately NOT in the hash: Arrays.hashCode is called with exactly the 11 listed fields (SpawnGroup.java:194), the same set equals (N2457) compares; spawn/payloads/team behavior belongs to other slices.',
    'UnitType/StatusEffect/ItemStack have NO hashCode() override in Java (verified by grep: only SpawnGroup.java itself declares hashCode) -- their element hash is the JVM identity hash, which arrives here as a precomputed input (null input = null object = 0); there is no GD function to port for them, and the hash must never be invented from a content name.',
    'SpawnGroup.hashCode() Windows Godot proof -- debt in GOAL.md section 5: the N2496 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=SPAWN_GROUP, **extra):
        return backed(typ, source, expr, rule, **extra)

    hash_code_inputs = {
        'group': a('Dictionary', 'public class SpawnGroup implements JsonSerializable, Cloneable', 'The SpawnGroup being hashed (SpawnGroup.java:22, `public class SpawnGroup implements JsonSerializable, Cloneable`): a Dictionary with the hashed fields type, end, begin, spacing, max, unitScaling, shields, shieldScaling, unitAmount, effect, items (the N2457 Dictionary model, camelCase keys unitScaling/unitAmount, items as {"item": <name>, "amount": <int>} or null) -- plus the unhashed spawn, payloads, team fields, which never affect the result.'),
        'type_hash': a('Variant', '    public UnitType type = UnitTypes.dagger;', 'The precomputed JVM identity hash of the type element (SpawnGroup.java:26, `    public UnitType type = UnitTypes.dagger;`): UnitType has NO hashCode() override, so its element hash is the JVM identity hash, which cannot be recomputed from the content name; null (type is null) contributes 0, exactly as Arrays.hashCode does for a null element.'),
        'effect_hash': a('Variant', '    public @Nullable StatusEffect effect;', 'The precomputed JVM identity hash of the effect element (SpawnGroup.java:48, `    public @Nullable StatusEffect effect;`): StatusEffect has NO hashCode() override, so its element hash is the JVM identity hash; null ("Null to disable") contributes 0.'),
        'items_hash': a('Variant', '    public @Nullable ItemStack items;', 'The precomputed JVM identity hash of the items element (SpawnGroup.java:50, `    public @Nullable ItemStack items;`): a single ItemStack, NOT an array, and ItemStack has NO hashCode() override (it overrides equals only), so its element hash is the JVM identity hash; null ("Null to disable") contributes 0.'),
    }
    hash_code_outputs = {
        'hash_code': a('int', '        return Arrays.hashCode(new Object[]{type, end, begin, spacing, max, unitScaling, shields, shieldScaling, unitAmount, effect, items});', 'The Java Arrays.hashCode of the 11 fields in Java order (SpawnGroup.java:194): result = 1, then result = 31 * result + element hash per field, with 32-bit signed wraparound; ints hash as themselves, floats via Float.hashCode = floatToIntBits (NaN canonicalizes to 0x7fc00000, -0.0f != 0.0f), null objects contribute 0.'),
    }
    return hash_code_inputs, hash_code_outputs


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
    hash_code_inputs, hash_code_outputs = definitions()

    entries = [
        ('N2496', HASH_CODE_OWNER, 'source_spawn_group_hash_code_state', SPAWN_GROUP, 'mindustry.game.SpawnGroup', JAVA_METHOD, hash_code_inputs, hash_code_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SpawnGroup.hashCode() state from SpawnGroup.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SpawnGroup.hashCode() state from SpawnGroup.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2496'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2496', dict(status='done', java_source=SPAWN_GROUP, java_class='mindustry.game.SpawnGroup', java_method=JAVA_METHOD, godot_owner=HASH_CODE_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2496'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
