"""UnitType.spawn(Team, float, float, float, Cons<Unit>) (N2800, bundled).

UnitType.spawn(Team, float, float, float, Cons<Unit>) is one of the six Planet/UnitType
methods of N2800 (research C8-39 SLOT-B5, Tier B,
MIRROR -- the bundle java_source contains /type/
via Planet and UnitType).

Frame: entity/file descriptor frame confirmed by the main thread at numbering 2026-12-16 (research C8-39 SLOT-B5, precedent entity-descriptor N2782/N2783): Planet reloadMeshAsync/init/getData are descriptor ops in Java order (getData file lookup plus JsonIO callee-result only, no F2 body); UnitType spawn cons callback and segment chain are descriptor ops; createIcons packer/atlas/pixmap legs are descriptor ops with the tread frame pixel math computed in GD.

GD home: SourceUnitTypeState.gd. After create (554) and before the spawn delegates (607) in Java order.
MIRROR: the bundle java_source contains /type/, so
after all six register scripts run, the merged
contract keyed by the '; '-joined godot_owner of
ALL bundle owners is created manually
(upsert_source_api_contract + shard rebuild, slices
shard before contracts shard) -- it does not
auto-generate from this script.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 0ae338d0 (2026-12-16) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
and prefix forms checked; sibling spawn overloads
owned by N2783, reloadMeshAsync call-lines in
N2757/N2794 are not a decl+body pair), the
decl+body pair 0-hit in every slice's exact_exprs,
the registry has 0 `source_unit_type_spawn_cons_state` symbols, planned
files absent, and the GD symbol 0-hit before this
slice. Method 4 of the six N2800 bundled
methods.

Bundled-slice note: this script registers ONLY
UnitType.spawn(Team, float, float, float, Cons<Unit>). The other five methods of the bundle
have their own register scripts and merge into the
SAME N2800 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N2701 precedent); the merge is idempotent
and order preserving, so the scripts run in bundle
order and any single run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/UnitType.java'
JAVA_CLASS = 'mindustry.type.UnitType'
PROOF = '/root/C08UnitTypeSpawnConsProof'
OWNER = 'SourceUnitTypeState.source_unit_type_spawn_cons_state'
PREFIX = 'source_unit_type_spawn_cons_state'
TESTS = ['test_c08_unit_type_spawn_cons_registration', 'test_all_c08_unit_type_spawn_cons_input_evidence_is_exact', 'test_unit_type_spawn_cons_state', 'test_reference_graph_and_actual_c08_unit_type_spawn_cons']
SLICE_SOURCES = ['core/src/mindustry/type/UnitType.java']
EXACT_EXPRS = ['    public Unit spawn(Team team, float x, float y, float rotation, @Nullable Cons<Unit> cons){', '        float offsetX = 0f, offsetY = 0f;', '        if(segmentUnits > 1 && sample instanceof Segmentc){', '            Tmp.v1.trns(rotation, segmentSpacing * segmentUnits / 2f);', '            offsetX = Tmp.v1.x;', '            offsetY = Tmp.v1.y;', '        }', '        Unit out = create(team);', '        out.rotation = rotation;', '        out.set(x + offsetX, y + offsetY);', '        out.add();', '        if(cons != null) cons.get(out);', '        if(segmentUnits > 1 && out instanceof Segmentc){', '            Unit last = out;', '            UnitType segType = segmentUnit == null ? this : segmentUnit;', '            for(int i = 0; i < segmentUnits; i++){', '                UnitType type = i == segmentUnits - 1 && segmentEndUnit != null ? segmentEndUnit : segType;', '                Unit next = type.create(team);', '                Tmp.v1.trns(rotation, segmentSpacing * (i + 1));', '                next.set(x - Tmp.v1.x + offsetX, y - Tmp.v1.y + offsetY);', '                next.rotation = rotation;', '                next.add();', '                ((Segmentc)last).addChild(next);', '                if(cons != null) cons.get(next);', '                last = next;', '            }', '        }', '        return out;', '    }']
JAVA_METHOD = 'UnitType.spawn(Team, float, float, float, Cons<Unit>)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['UnitType.spawn(Team, float, float, float, Cons<Unit>) Windows Godot proof -- debt in GOAL.md section 5: the N2800 proof runs headless on Linux here and waits for a Windows Godot run.', 'UnitType.spawn(Team, float, float, float, Cons<Unit>) is CLEAN, verified FREE-check 6 steps at HEAD 0ae338d0 (2026-12-16): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand and prefix checked; sibling spawn overloads are owned by N2783, reloadMeshAsync call-lines in N2757/N2794 are not a decl+body pair), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_unit_type_spawn_cons_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame (research C8-39 SLOT-B5): Frame: entity/file descriptor frame confirmed by the main thread at numbering 2026-12-16 (research C8-39 SLOT-B5, precedent entity-descriptor N2782/N2783): Planet reloadMeshAsync/init/getData are descriptor ops in Java order (getData file lookup plus JsonIO callee-result only, no F2 body); UnitType spawn cons callback and segment chain are descriptor ops; createIcons packer/atlas/pixmap legs are descriptor ops with the tread frame pixel math computed in GD.', "Bundled-slice note: this script registers ONLY UnitType.spawn(Team, float, float, float, Cons<Unit>). The six methods of the N2800 bundle (Planet.reloadMeshAsync(); Planet.init(); Planet.getData(); UnitType.spawn(Team, float, float, float, Cons<Unit>); UnitType.spawn(Position, Team); UnitType.createIcons(MultiPacker)) have their own register scripts and merge into the SAME N2800 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2701 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", "GD home: SourceUnitTypeState.gd. After create (554) and before the spawn delegates (607) in Java order. MIRROR: bundle java_source contains /type/ (Planet, UnitType); merged contract keyed by '; '-joined godot_owner of ALL bundle owners, created manually (upsert_source_api_contract + shard rebuild, slices before contracts).", 'UnitType.spawn(Team, float, float, float, Cons<Unit>) live side effects are descriptor ops only; no live entity/file/packer object is ported.']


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
        'type_desc': a('Dictionary', '        Unit out = create(team);', 'Type descriptor: segment_units, segment_spacing, segment_unit, segment_end_unit identities.'),
        'team': a('Variant', '        Unit out = create(team);', 'Team identity passed to every create.'),
        'x': a('float', '        out.set(x + offsetX, y + offsetY);', 'Spawn x before the segment offset.'),
        'y': a('float', '        out.set(x + offsetX, y + offsetY);', 'Spawn y before the segment offset.'),
        'rotation': a('float', '        out.rotation = rotation;', 'Rotation in degrees for trns and every unit.'),
        'cons': a('Variant', '        if(cons != null) cons.get(out);', 'Cons callback identity or null; called for out and each segment.'),
        'sample_is_segmentc': a('bool', '        if(segmentUnits > 1 && sample instanceof Segmentc){', 'sample instanceof Segmentc gates only the offset computation.'),
        'out_is_segmentc': a('bool', '        if(segmentUnits > 1 && out instanceof Segmentc){', 'out instanceof Segmentc gates only the segment chain.'),
        'units': a('Array', '                Unit next = type.create(team);', 'Precomputed created unit dicts: out first, then one per segment iteration.'),
    }
    method_outputs = {
        'unit': a('Dictionary', '        return out;', 'The head unit dict with type, team, position and rotation set.'),
        'units': a('Array', '                ((Segmentc)last).addChild(next);', 'All spawned unit dicts in spawn order (segmentUnits + 1 when chained).'),
        'ops': a('Array', '        out.add();', 'Descriptor ops in Java order: create, set, add, cons, chain legs.'),
        'offset_x': a('float', '            offsetX = Tmp.v1.x;', 'trns(rotation, segmentSpacing * segmentUnits / 2).x or 0.'),
        'offset_y': a('float', '            offsetY = Tmp.v1.y;', 'trns(rotation, segmentSpacing * segmentUnits / 2).y or 0.'),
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
        ('N2800', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2800', {})
    source_symbols.upsert_source_slice(GODOT, 'N2800', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), JAVA_CLASS),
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
