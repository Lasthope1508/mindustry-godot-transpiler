"""Register UnitType.sense(LAccess) (N2674, bundled).

UnitType.sense(LAccess) (UnitType.java:1433-1445) is one of the
three bundled methods of N2674 (batch C8-39, C8-32 SLOT-B5, Tier
B, MIRROR): a switch expression over the sensor -- health and
maxHealth return health, armor, range converted to tiles, size
in tiles, item capacity, speed in tiles per second, payload
capacity in tiles (zero when the sample unit is not a payload
carrier), logic id, NaN by default -- on
`public class UnitType extends UnlockableContent implements Senseable{`
(UnitType.java:43). Frame (draft C8-32 SLOT-B5): the sensor name
plus the precomputed field values; the range arrives already
converted to tiles (the World.conv(maxRange) call-line at 1437 is
the distinctive return anchor -- callee body NOT quoted, NOT a
twin) and GD does the size, speed and payload divisions itself.
The live UnitType and its sample unit are never carried into the
frame.

NOT a twin-register: java_method `UnitType.sense(LAccess)` is
0-hit in the ledger and the distinctive armor/range/size/speed/
payloadCapacity case lines are 0-hit in ledger exact_exprs
(main-thread FREE-check plus body-literal check at HEAD
83839562); the shared sense decl line, the generic switch line
and the health/itemCapacity/id/default case lines also appear in
Block.sense (N1363), a different method -- the decl+body pair
decides, not a twin. senseObject() is NOT ported here (twin via
N1365). One slice source for the method itself:
core/src/mindustry/type/UnitType.java.

Bundled-slice note: this script registers ONLY
UnitType.sense(LAccess). The other two methods of N2674
(Item.sense(LAccess), Liquid.sense(LAccess)) have their own
register scripts and merge into the SAME N2674 ledger entry
(combined java_method / godot_owner / runtime_proof joined with
"; ", the N1800/N1999 precedent); the merge is idempotent and
order preserving, so the scripts run in draft order. MIRROR:
java_source is under /type/, so after all three register scripts
run, the merged contract keyed by the "; "-joined godot_owner is
created manually (upsert_source_api_contract + shard rebuild,
slices shard before contracts shard) -- it does not auto-generate
from this script.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/UnitType.java'
PROOF = '/root/C08UnitTypeSenseProof'
OWNER = 'SourceUnitTypeState.source_unit_type_sense_state'
TESTS = ['test_c08_unit_type_sense_registration', 'test_all_c08_unit_type_sense_input_evidence_is_exact', 'test_unit_type_sense_state', 'test_reference_graph_and_actual_c08_unit_type_sense']
SLICE_SOURCES = ['core/src/mindustry/type/UnitType.java']
EXACT_EXPRS = ['    public double sense(LAccess sensor){', '        return switch(sensor){', '            case health, maxHealth -> health;', '            case armor -> armor;', '            case range -> World.conv(maxRange);', '            case size -> hitSize / tilesize;', '            case itemCapacity -> itemCapacity;', '            case speed -> speed * 60f / tilesize;', '            case payloadCapacity -> sample instanceof Payloadc ? payloadCapacity / tilePayload : 0f;', '            case id -> getLogicId();', '            default -> Double.NaN;', 'public class UnitType extends UnlockableContent implements Senseable{']
JAVA_METHOD = 'UnitType.sense(LAccess)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['UnitType.sense(LAccess) Windows Godot proof -- debt in GOAL.md section 5: the N2674 proof runs headless on Linux here and waits for a Windows Godot run.', 'UnitType.sense(LAccess) is CLEAN, verified at HEAD 83839562: java_method `UnitType.sense(LAccess)` is 0-hit in the ledger, the distinctive armor/range/size/speed/payloadCapacity case lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_unit_type_sense` symbols before this slice. No twin-register needed.', 'Frame (C8-32 SLOT-B5): the sensor name plus the precomputed field values (health, armor, hit size, item capacity, speed, payload capacity, logic id, tilesize and tile payload); the range arrives already converted to tiles and GD does the size (hitSize / tilesize), speed (speed * 60 / tilesize) and payload (payloadCapacity / tilePayload, zero for a non-payload sample) divisions itself. The live UnitType and its sample unit are never carried into the frame.', 'The range case calls World.conv(maxRange) (UnitType.java:1437) as a call-line only: the frame passes max_range_tiles precomputed and the World.conv callee body is NOT quoted or ported here (World.conv stays twin-pending); the distinctive case line is the return anchor because the generic switch line is quoted by unrelated sense slices.', 'senseObject() is NOT ported in this slice: Item/Liquid/UnitType.senseObject() are twins via N1365 (Block.senseObject, byte-identical body) awaiting group twin-register approval; only sense(LAccess) is registered here.', 'The other two methods of the N2674 bundle (Item.sense(LAccess), Liquid.sense(LAccess)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY UnitType.sense(LAccess).', 'MIRROR bundle (java_source under /type/): the merged contract keyed by the "; "-joined godot_owner is created manually after all three register scripts run (upsert_source_api_contract + shard rebuild, slices shard before contracts shard); the individual contracts stay canonical-only.']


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
        'sensor': a('String', '    public double sense(LAccess sensor){', 'The LAccess sensor name (UnitType.java:1433): the switch selector; unmatched sensors fall through to the NaN default.'),
        'health': a('float', '            case health, maxHealth -> health;', 'The precomputed health field (UnitType.java:86, read at 1435): returned for both the health and maxHealth sensors.'),
        'armor': a('float', '            case armor -> armor;', 'The precomputed armor field (UnitType.java:88, read at 1436): returned for the armor sensor.'),
        'max_range_tiles': a('float', '            case range -> World.conv(maxRange);', 'The precomputed World.conv(maxRange) value (UnitType.java:1437): the max range (UnitType.java:92) already converted from pixels to tiles frame-side; the World.conv callee body is not quoted or ported here.'),
        'hit_size': a('float', '            case size -> hitSize / tilesize;', 'The precomputed hitSize field (UnitType.java:70, read at 1438): divided by tilesize in GD for the size sensor.'),
        'tilesize': a('float', '            case size -> hitSize / tilesize;', 'The precomputed Vars.tilesize value (Vars.java:135, read at UnitType.java:1438 and 1440): pixels per tile, the divisor for the size and speed sensors.'),
        'item_capacity': a('int', '            case itemCapacity -> itemCapacity;', 'The precomputed itemCapacity field (UnitType.java:378, read at 1439): returned as a double for the itemCapacity sensor.'),
        'speed': a('float', '            case speed -> speed * 60f / tilesize;', 'The precomputed speed field (UnitType.java:56, read at 1440): GD computes speed * 60 / tilesize (tiles per second) for the speed sensor.'),
        'sample_is_payloadc': a('bool', '            case payloadCapacity -> sample instanceof Payloadc ? payloadCapacity / tilePayload : 0f;', 'The precomputed sample instanceof Payloadc bool (UnitType.java:1441): whether the sample unit (UnitType.java:356) is a payload carrier; false senses zero payload capacity. The live sample unit is never carried into the frame.'),
        'payload_capacity': a('float', '            case payloadCapacity -> sample instanceof Payloadc ? payloadCapacity / tilePayload : 0f;', 'The precomputed payloadCapacity field (UnitType.java:119, read at 1441): divided by tilePayload in GD for the payloadCapacity sensor.'),
        'tile_payload': a('float', '            case payloadCapacity -> sample instanceof Payloadc ? payloadCapacity / tilePayload : 0f;', 'The precomputed Vars.tilePayload value (Vars.java:137, read at UnitType.java:1441): tilesize squared, the divisor converting payload capacity to tiles.'),
        'logic_id': a('int', '            case id -> getLogicId();', 'The precomputed getLogicId() value (UnitType.java:1442, UnlockableContent.java:136-138): the logic registry id of this unit type, returned as a double. The live logic registry is never carried into the frame.'),
    }
    method_outputs = {
        'sense': a('float', '            default -> Double.NaN;', 'The sense output (UnitType.java:1433-1445): the switched field value for the nine named sensors, NaN by default.'),
    }
    return method_inputs, method_outputs

def verify():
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
        ('N2674', OWNER, 'source_unit_type_sense', JAVA_FILE, 'mindustry.type.UnitType', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed UnitType.sense(LAccess) state from UnitType.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed UnitType.sense(LAccess) state from UnitType.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2674', {})
    source_symbols.upsert_source_slice(GODOT, 'N2674', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.UnitType'),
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
