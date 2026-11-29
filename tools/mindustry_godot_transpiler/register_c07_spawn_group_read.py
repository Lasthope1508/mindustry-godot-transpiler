"""Register SpawnGroup.read(Json, JsonValue) (N2504).

SpawnGroup.read(Json, JsonValue) (SpawnGroup.java:131-156) is one
slice (batch C8-6 slot 1): a CONDITIONAL mutator that reads the
group back from the sparse JSON object write() (N2503) produced.
The unconditional fields are always overwritten from the data
dict, with the Java field defaults when a key is missing -- type
from the "type" name (:132-135), begin 0 (:136), end never
(:137), spacing 1 (:138), max 40 (:139), unitScaling from the
RENAMED key "scaling" default never (:140), shields 0 (:141),
shieldScaling 0 (:142), unitAmount from the RENAMED key "amount"
default 1 (:143), spawn -1 (:144). The conditional fields are
only overwritten when their key is present -- payloads (:145),
items (:146), team (:147). The effect is the legacy boss-ID
branch (:151-154): a numeric "effect" equal to 8 means
StatusEffects.boss, otherwise the effect comes from the
content.statusEffect lookup of the string effect, or of "none"
when the effect is absent or not a string.

The content lookups are precomputed inputs, never ported:
content.unit(LegacyIO.unitMap.get(tname, tname)) arrives as
resolved_type (the looked-up UnitType name, or null) plus the
resolved_type_internal flag (whether that type is internal) --
the fallback `if(type == null || type.internal) type =
UnitTypes.dagger;` (:135) is applied by GD itself; a missing
"type" key defaults to "dagger" before the lookup (:132), so
the caller resolves the lookup for "dagger" in that case.
content.statusEffect(name) arrives as resolved_effect (the
looked-up StatusEffect name, or null) for the effective name
(the string effect, or "none"). The content::unit-mapped
payloads arrive as mapped_payloads -- the Array AFTER the
content::unit mapping but BEFORE removeAll, so GD itself does
the `removeAll(t -> t == null)` (:145) and the proof pins it.
json.readValue(ItemStack.class, ...) arrives as items_value,
the parsed {"item": <name>, "amount": <int>} shape
(JsonIO.java:263-276, the same shape write N2503 used).
Team.get(id) arrives as team_value, a Dictionary {"id": <int>}
or null (the TileModuleProof precedent).

Missing keys fall back to the Java FIELD defaults
(SpawnGroup.java:25-52: end never = Integer.MAX_VALUE =
2147483647, max 40, unitScaling never = (float)
Integer.MAX_VALUE = 2147483648.0), NOT this file's
SPAWN_GROUP_*_DEFAULT fill constants (end 999999999, max 60,
unitScaling 1.0), which are the getSpawned/equals/hashCode/copy
missing-key model -- the N2503 trap, mirrored here because read
defaults must mirror write's sparse conditions exactly. Floats
pass through un-narrowed: the GD double IS the decimal model of
the float32 value (the N2503 precedent). GD mutates the input
group Dictionary in place (Java mutates `this`) and returns it
in the one-key envelope {"read": group} (the N2503 envelope
precedent); payloads get a fresh filtered Array and items a
duplicate Dictionary, so the mutated group does not alias the
lookup inputs. NOT a twin-register: all 18 body lines are
0-hit in ledger exact_exprs (main-thread verified). The bare
signature `public void read(Json json, JsonValue data){` is NOT
registered: it is already an exact_expr of N1783
(Attributes.read, a different class with a different body) as a
shared override signature only -- the N2481/N2503 precedent.
One GD function on the existing file
SourceWaveSpawnRuntimeState.gd (home of the earlier SpawnGroup
slices), placed BETWEEN source_spawn_group_write_state and
source_spawn_group_to_string_state because read(Json, JsonValue)
(:131-156) comes after write(Json) (:112-128) and before
toString() (:159-172) in SpawnGroup.java. Round-trip with write()
is pinned field-by-field by the proof but the write->read
round-trip as a combined operation is NOT a separate slice.
One slice source: SpawnGroup.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
SPAWN_GROUP = 'core/src/mindustry/game/SpawnGroup.java'
PROOF = '/root/C07SpawnGroupReadProof'
READ_OWNER = 'SourceWaveSpawnRuntimeState.source_spawn_group_read_state'
TESTS = ['test_c07_spawn_group_read_registration', 'test_all_c07_spawn_group_read_input_evidence_is_exact', 'test_spawn_group_read_state', 'test_reference_graph_and_actual_c07_spawn_group_read']
# The 1 slice source the N2504 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/game/SpawnGroup.java',
]
EXACT_EXPRS = [
    '        String tname = data.getString("type", "dagger");',
    '        type = content.unit(LegacyIO.unitMap.get(tname, tname));',
    '        if(type == null || type.internal) type = UnitTypes.dagger;',
    '        begin = data.getInt("begin", 0);',
    '        end = data.getInt("end", never);',
    '        spacing = data.getInt("spacing", 1);',
    '        max = data.getInt("max", 40);',
    '        unitScaling = data.getFloat("scaling", never);',
    '        shields = data.getFloat("shields", 0);',
    '        shieldScaling = data.getFloat("shieldScaling", 0);',
    '        unitAmount = data.getInt("amount", 1);',
    '        spawn = data.getInt("spawn", -1);',
    '        if(data.has("payloads")) payloads = Seq.with(json.readValue(String[].class, data.get("payloads"))).map(content::unit).removeAll(t -> t == null);',
    '        if(data.has("items")) items = json.readValue(ItemStack.class, data.get("items"));',
    '        if(data.has("team")) team = Team.get(data.getInt("team"));',
    '        if(data.has("effect") && data.get("effect").isNumber() && data.getInt("effect", -1) == 8){',
    '            effect = StatusEffects.boss;',
    '            effect = content.statusEffect(data.has("effect") && data.get("effect").isString() ? data.getString("effect", "none") : "none");',
]
JAVA_METHOD = 'SpawnGroup.read(Json, JsonValue)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'The content lookups are precomputed inputs, never ported here: content.unit(LegacyIO.unitMap.get(tname, tname)) (SpawnGroup.java:134) arrives as resolved_type + resolved_type_internal, content.statusEffect(name) (:154) as resolved_effect, the content::unit-mapped payloads (:145) as mapped_payloads, json.readValue(ItemStack.class, ...) (:146) as items_value, and Team.get(id) (:147) as team_value -- a later slice could port the lookups themselves, but read() only consumes their results.',
    'LegacyIO.unitMap (SpawnGroup.java:134, `LegacyIO.unitMap.get(tname, tname)` -- the legacy unit-name map, missing names pass through unchanged) is NOT ported: it arrives folded into the resolved_type precomputed input; the caller applies the map before the content.unit lookup.',
    'The bare signature `public void read(Json json, JsonValue data){` (SpawnGroup.java:131) is NOT registered: it is already an exact_expr of N1783 (Attributes.read, a different class with a different body) as a shared override signature only -- the N2481/N2503 precedent -- so the registered exact_exprs are the 18 body lines.',
    'Missing keys fall back to the Java FIELD defaults (SpawnGroup.java:25-52: end never = 2147483647, max 40, unitScaling never = 2147483648.0), NOT this file\'s SPAWN_GROUP_*_DEFAULT fill constants -- the N2503 trap, mirrored here because read defaults must mirror write\'s sparse conditions exactly.',
    'SpawnGroup.read(Json, JsonValue) Windows Godot proof -- debt in GOAL.md section 5: the N2504 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=SPAWN_GROUP, **extra):
        return backed(typ, source, expr, rule, **extra)

    read_inputs = {
        'group': a('Dictionary', 'public class SpawnGroup implements JsonSerializable, Cloneable', 'The SpawnGroup being read into (SpawnGroup.java:22, `public class SpawnGroup implements JsonSerializable, Cloneable`): a Dictionary with the 14 fields type, end, begin, spacing, max, unitScaling, shields, shieldScaling, unitAmount, spawn, payloads, effect, items (the N2457 Dictionary model, camelCase keys unitScaling/unitAmount, items as {"item": <name>, "amount": <int>} or null, payloads as an Array of UnitType name strings or null) and team as a Dictionary {"id": <int>} or null -- GD mutates it in place, exactly as Java mutates `this`, and returns it in the {"read": ...} envelope.'),
        'data': a('Dictionary', '        String tname = data.getString("type", "dagger");', 'The JsonValue data being read (SpawnGroup.java:131, `public void read(Json json, JsonValue data)`): a Dictionary with the sparse keys write() (N2503) produced -- "type", "begin", "end", "spacing", "max", "scaling" (renamed from unitScaling), "shields", "shieldScaling", "amount" (renamed from unitAmount), "effect", "spawn", "payloads", "items", "team" -- missing keys fall back to the Java field defaults (end never, max 40, unitScaling never), NOT the file\'s SPAWN_GROUP_*_DEFAULT fill constants.'),
        'resolved_type': a('Variant', '        type = content.unit(LegacyIO.unitMap.get(tname, tname));', 'The precomputed content.unit lookup result (SpawnGroup.java:134, `type = content.unit(LegacyIO.unitMap.get(tname, tname));`): the looked-up UnitType name string, or null when the (legacy-mapped) name has no content -- the caller applies LegacyIO.unitMap.get(tname, tname) first, then content.unit; GD only applies the dagger fallback on this value, never the lookup itself.'),
        'resolved_type_internal': a('bool', '        if(type == null || type.internal) type = UnitTypes.dagger;', 'Whether the resolved type is internal (SpawnGroup.java:135, `if(type == null || type.internal) type = UnitTypes.dagger;`): true when the looked-up UnitType has internal == true -- GD falls back to "dagger" when this is true, exactly as Java does; a null resolved_type falls back regardless of this flag.'),
        'resolved_effect': a('Variant', '            effect = content.statusEffect(data.has("effect") && data.get("effect").isString() ? data.getString("effect", "none") : "none");', 'The precomputed content.statusEffect lookup result (SpawnGroup.java:154): the looked-up StatusEffect name string, or null when the name has no content -- the effective name is the string "effect" when present and a string, else "none"; GD only assigns this value, never the lookup itself. Not consulted when the effect is the numeric legacy boss ID 8.'),
        'mapped_payloads': a('Array', '        if(data.has("payloads")) payloads = Seq.with(json.readValue(String[].class, data.get("payloads"))).map(content::unit).removeAll(t -> t == null);', 'The content::unit-mapped payload names (SpawnGroup.java:145, `payloads = Seq.with(json.readValue(String[].class, data.get("payloads"))).map(content::unit).removeAll(t -> t == null);`): an Array of UnitType name strings or null, AFTER the content::unit mapping but BEFORE removeAll -- GD itself removes the nulls and stores a fresh filtered Array, so the proof pins the removeAll; only consulted when the data has the "payloads" key.'),
        'items_value': a('Variant', '        if(data.has("items")) items = json.readValue(ItemStack.class, data.get("items"));', 'The parsed ItemStack value (SpawnGroup.java:146, `items = json.readValue(ItemStack.class, data.get("items"));`): a Dictionary {"item": <name>, "amount": <int>} (the JsonIO.java:263-276 serializer shape, the same shape write N2503 used), or null -- only consulted when the data has the "items" key; GD stores a duplicate, so the mutated group does not alias this input.'),
        'team_value': a('Variant', '        if(data.has("team")) team = Team.get(data.getInt("team"));', 'The precomputed Team.get(id) result (SpawnGroup.java:147, `team = Team.get(data.getInt("team"));`): a Dictionary {"id": <int>} (the TileModuleProof precedent) or null -- only consulted when the data has the "team" key.'),
    }
    read_outputs = {
        'read': a('Dictionary', '        if(type == null || type.internal) type = UnitTypes.dagger;', 'The mutated group (SpawnGroup.java:131-156): the same input group Dictionary, mutated in place exactly as Java mutates `this` -- unconditional fields always overwritten from the data (with Java field defaults for missing keys), conditional fields (payloads/items/team) overwritten only when their key is present, the type fallen back to "dagger" on a null or internal lookup, and the effect set to "boss" for the numeric legacy ID 8 or to the resolved_effect lookup otherwise -- returned in the one-key envelope {"read": group}.'),
    }
    return read_inputs, read_outputs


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
    read_inputs, read_outputs = definitions()

    entries = [
        ('N2504', READ_OWNER, 'source_spawn_group_read_state', SPAWN_GROUP, 'mindustry.game.SpawnGroup', JAVA_METHOD, read_inputs, read_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SpawnGroup.read(Json, JsonValue) state from SpawnGroup.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SpawnGroup.read(Json, JsonValue) state from SpawnGroup.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2504'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2504', dict(status='done', java_source=SPAWN_GROUP, java_class='mindustry.game.SpawnGroup', java_method=JAVA_METHOD, godot_owner=READ_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2504'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
