"""Register SpawnGroup.write(Json) (N2503).

SpawnGroup.write(Json) (SpawnGroup.java:112-128) is one slice
(batch C8-5 slot 3): a SPARSE write of the group as a JSON
object. `if(type == null) type = UnitTypes.dagger;` (:113)
mutates the group first, then "type" is ALWAYS written
(:114); every other key is written only when its field
differs from the Java field default -- begin != 0 (:115),
end != never (:116), spacing != 1 (:117), max != 40
(:118), unitScaling != never (:119), shields != 0 (:120),
shieldScaling != 0 (:121), unitAmount != 1 (:122), effect
!= null (:123), spawn != -1 (:124), payloads non-null AND
non-empty (:125), items non-null AND amount > 0 (:126),
team != null (:127). Two keys are RENAMED relative to
their fields: unitScaling is written as "scaling" (:119)
and unitAmount as "amount" (:122). The key order is fixed
by the Java body: type, begin, end, spacing, max, scaling,
shields, shieldScaling, amount, effect, spawn, payloads,
items, team (GD Dictionary keeps insertion order, and the
test pins it). The arc Json parameter itself is NOT
modeled: Json + JsonIO serializers are fixed
infrastructure, and only the ItemStack serializer shape
(JsonIO.java:263-276, {"item": <name>, "amount": <int>})
matters for the "items" value. GD builds the written
object as a fresh Dictionary and returns it in the
one-key envelope {"write": ...} (the N2492/N2498 envelope
precedent). The type mutation IS ported: GD writes
"dagger" into the input Dictionary's "type" key when it
is null/missing, exactly as Java assigns the field --
callers reusing the group after write see "dagger".
Missing keys fall back to the Java FIELD defaults
(SpawnGroup.java:25-52: end never = Integer.MAX_VALUE,
max 40, unitScaling never), NOT this file's
SPAWN_GROUP_*_DEFAULT fill constants (end 999999999, max
60, unitScaling 1.0), which are the
getSpawned/equals/hashCode/copy missing-key model; using
them here would emit keys Java never writes for a default
group. Floats pass through un-narrowed: the GD double IS
the decimal model of the float32 value (str(0.1) is
"0.1", as Java Float.toString(0.1f) is), while narrowing
through _float32 would corrupt the JSON display value
(0.10000000149...). Team is modeled as a Dictionary
{"id": <int>} (the TileModuleProof precedent); write
emits team.id as an int. A null payload element would
NPE in Java (payloads.map(u -> u.name), :125) -- read()
removes nulls, so null elements are not modeled here.
NOT a twin-register: all 15 body literals are 0-hit in
ledger exact_exprs (main-thread verified). The bare
signature `public void write(Json json){` is NOT
registered: it is already an exact_expr of N1783
(Attributes.write, a different class with a different
body) as a shared override signature only -- the N2481
precedent. One GD function on the existing file
SourceWaveSpawnRuntimeState.gd (home of the earlier
SpawnGroup slices), placed BETWEEN
source_wave_spawn_can_spawn_state and
source_spawn_group_to_string_state because write(Json)
(:112-128) comes after canSpawn() (:62-64) and before
toString() (:159-172) in SpawnGroup.java. Round-trip
with read() is NOT part of this slice. One slice source:
SpawnGroup.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
SPAWN_GROUP = 'core/src/mindustry/game/SpawnGroup.java'
PROOF = '/root/C07SpawnGroupWriteProof'
WRITE_OWNER = 'SourceWaveSpawnRuntimeState.source_spawn_group_write_state'
TESTS = ['test_c07_spawn_group_write_registration', 'test_all_c07_spawn_group_write_input_evidence_is_exact', 'test_spawn_group_write_state', 'test_reference_graph_and_actual_c07_spawn_group_write']
# The 1 slice source the N2503 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/game/SpawnGroup.java',
]
EXACT_EXPRS = [
    '        if(type == null) type = UnitTypes.dagger;',
    '        json.writeValue("type", type.name);',
    '        if(begin != 0) json.writeValue("begin", begin);',
    '        if(end != never) json.writeValue("end", end);',
    '        if(spacing != 1) json.writeValue("spacing", spacing);',
    '        if(max != 40) json.writeValue("max", max);',
    '        if(unitScaling != never) json.writeValue("scaling", unitScaling);',
    '        if(shields != 0) json.writeValue("shields", shields);',
    '        if(shieldScaling != 0) json.writeValue("shieldScaling", shieldScaling);',
    '        if(unitAmount != 1) json.writeValue("amount", unitAmount);',
    '        if(effect != null) json.writeValue("effect", effect.name);',
    '        if(spawn != -1) json.writeValue("spawn", spawn);',
    '        if(payloads != null && payloads.any()) json.writeValue("payloads", payloads.map(u -> u.name).toArray(String.class));',
    '        if(items != null && items.amount > 0) json.writeValue("items", items);',
    '        if(team != null) json.writeValue("team", team.id);',
]
JAVA_METHOD = 'SpawnGroup.write(Json)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'SpawnGroup.read(Json, JsonValue) (SpawnGroup.java:131-157, JSON deserialization with content lookup) is NOT in this slice: read belongs to a later slice (backup B of batch C8-5); round-trip write->read is not part of write.',
    'The arc Json parameter itself is NOT modeled: Json + JsonIO serializers are fixed infrastructure, not group state; only the ItemStack serializer shape (JsonIO.java:263-276, {"item": <name>, "amount": <int>}) is ported, for the "items" value.',
    'The type mutation `if(type == null) type = UnitTypes.dagger;` (SpawnGroup.java:113) IS ported: GD writes "dagger" into the input Dictionary\'s "type" key when it is null/missing -- callers reusing the group after write see "dagger", exactly as Java assigns the field; the proof pins this.',
    'Missing keys fall back to the Java FIELD defaults (SpawnGroup.java:25-52: end never = Integer.MAX_VALUE, max 40, unitScaling never), NOT this file\'s SPAWN_GROUP_*_DEFAULT fill constants (end 999999999, max 60, unitScaling 1.0), which are the getSpawned/equals/hashCode/copy missing-key model -- using them here would emit keys Java never writes for a default group.',
    'SpawnGroup.write(Json) Windows Godot proof -- debt in GOAL.md section 5: the N2503 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=SPAWN_GROUP, **extra):
        return backed(typ, source, expr, rule, **extra)

    write_inputs = {
        'group': a('Dictionary', 'public class SpawnGroup implements JsonSerializable, Cloneable', 'The SpawnGroup being written (SpawnGroup.java:22, `public class SpawnGroup implements JsonSerializable, Cloneable`): a Dictionary with the 14 fields type, end, begin, spacing, max, unitScaling, shields, shieldScaling, unitAmount, spawn, payloads, effect, items (the N2457 Dictionary model, camelCase keys unitScaling/unitAmount, items as {"item": <name>, "amount": <int>} or null, payloads as an Array of UnitType name strings or null) and team as a Dictionary {"id": <int>} or null -- missing keys fall back to the Java field defaults (end never, max 40, unitScaling never), NOT the file\'s SPAWN_GROUP_*_DEFAULT fill constants.'),
    }
    write_outputs = {
        'write': a('Dictionary', '        json.writeValue("type", type.name);', 'The written JSON object (SpawnGroup.java:114-127): a fresh Dictionary with "type" always present (null type becomes "dagger", mutating the input group per SpawnGroup.java:113), and every other key present only when its field differs from the Java field default, in Java body order -- type, begin, end, spacing, max, scaling, shields, shieldScaling, amount, effect, spawn, payloads, items, team; unitScaling is written as "scaling" and unitAmount as "amount"; payloads is a fresh Array of name strings; items is a fresh {"item", "amount"} Dictionary; team is the team id int.'),
    }
    return write_inputs, write_outputs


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
    write_inputs, write_outputs = definitions()

    entries = [
        ('N2503', WRITE_OWNER, 'source_spawn_group_write_state', SPAWN_GROUP, 'mindustry.game.SpawnGroup', JAVA_METHOD, write_inputs, write_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SpawnGroup.write(Json) state from SpawnGroup.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SpawnGroup.write(Json) state from SpawnGroup.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2503'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2503', dict(status='done', java_source=SPAWN_GROUP, java_class='mindustry.game.SpawnGroup', java_method=JAVA_METHOD, godot_owner=WRITE_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2503'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
