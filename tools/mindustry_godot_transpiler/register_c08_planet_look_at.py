"""Register Planet.lookAt(Sector, Vec3) (N2675, bundled).

Planet.lookAt(Sector, Vec3) (Planet.java:692-694) is one of
the four bundled methods of N2675 (batch C8-39, C8-32
SLOT-B6, Tier B, MIRROR): the sector tile direction
un-rotated by the planet self-rotation -- tile.v rotated
around Y by the NEGATED rotation -- on `public class Planet
extends UnlockableContent{` (Planet.java:31). Frame (draft
C8-32 SLOT-B6): the tile vector plus the precomputed
rotation in degrees; getRotation() itself is NOT ported
(randomSeed frame) and its body is not quoted; the live
Sector is never carried into the frame.

NOT a twin-register: java_method `Planet.lookAt(Sector,
Vec3)` is 0-hit in the ledger and the distinctive return
line is 0-hit in ledger exact_exprs (main-thread
FREE-check plus body-literal check at HEAD a244c327). One
slice source for the method itself:
core/src/mindustry/type/Planet.java.

Bundled-slice note: this script registers ONLY
Planet.lookAt(Sector, Vec3). The other three methods of
N2675 (Planet.updateTotalRadius(), Planet.getOrbitAngle(),
Planet.getTransform(Mat3D)) have their own register
scripts and merge into the SAME N2675 ledger entry
(combined java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N1999 precedent); the merge is
idempotent and order preserving, so the scripts run in
Java order. MIRROR: java_source is under /type/, so after
all four register scripts run, the merged contract keyed
by the "; "-joined godot_owner is created manually
(upsert_source_api_contract + shard rebuild, slices shard
before contracts shard) -- it does not auto-generate from
this script.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Planet.java'
PROOF = '/root/C08PlanetLookAtProof'
OWNER = 'SourceContentRegistryRuntimeState.source_planet_look_at_state'
TESTS = ['test_c08_planet_look_at_registration', 'test_all_c08_planet_look_at_input_evidence_is_exact', 'test_planet_look_at_state', 'test_reference_graph_and_actual_c08_planet_look_at']
SLICE_SOURCES = ['core/src/mindustry/type/Planet.java']
EXACT_EXPRS = ['    public Vec3 lookAt(Sector sector, Vec3 out){', '        return out.set(sector.tile.v).rotate(Vec3.Y, -getRotation());', 'public class Planet extends UnlockableContent{']
JAVA_METHOD = 'Planet.lookAt(Sector, Vec3)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Planet.lookAt(Sector, Vec3) Windows Godot proof -- debt in GOAL.md section 5: the N2675 proof runs headless on Linux here and waits for a Windows Godot run.', 'Planet.lookAt(Sector, Vec3) is CLEAN, verified at HEAD a244c327: java_method `Planet.lookAt(Sector, Vec3)` is 0-hit in the ledger, the distinctive return line is 0-hit in ledger exact_exprs, and the registry has 0 `source_planet_look_at` symbols before this slice. No twin-register needed.', 'Frame (C8-32 SLOT-B6): the sector tile vector plus the precomputed rotation in degrees; GD rotates the vector around Y by the negated rotation (arc Vec3.rotate formula). The live Sector is never carried into the frame.', 'getRotation() is NOT ported here: it uses Mathf.randomSeed (randomSeed frame undecided, draft C8-32 section 7); the frame passes the rotation precomputed and the callee body is not quoted. The out argument is overwritten by set(), so its prior contents never enter the frame.', 'The other three methods of the N2675 bundle (Planet.updateTotalRadius(), Planet.getOrbitAngle(), Planet.getTransform(Mat3D)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Planet.lookAt(Sector, Vec3).', 'MIRROR bundle (java_source under /type/): the merged contract keyed by the "; "-joined godot_owner is created manually after all four register scripts run (upsert_source_api_contract + shard rebuild, slices shard before contracts shard); the individual contracts stay canonical-only.']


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
        'tile_v': a('Vector3', '        return out.set(sector.tile.v).rotate(Vec3.Y, -getRotation());', 'The precomputed sector.tile.v vector (Planet.java:693, Sector.tile Sector.java:29) as a Vector3: the sector tile direction on the unit sphere. The live Sector is never carried into the frame.'),
        'rotation': a('float', '        return out.set(sector.tile.v).rotate(Vec3.Y, -getRotation());', 'The precomputed getRotation() value in degrees (Planet.java:693): GD rotates by its negation around Y. getRotation() itself is not ported here (randomSeed frame).'),
    }
    method_outputs = {
        'look_at': a('Vector3', '        return out.set(sector.tile.v).rotate(Vec3.Y, -getRotation());', 'The lookAt output (Planet.java:692-694): the tile vector rotated around Y by -rotation, y component untouched.'),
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
        ('N2675', OWNER, 'source_planet_look_at', JAVA_FILE, 'mindustry.type.Planet', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Planet.lookAt(Sector, Vec3) state from Planet.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Planet.lookAt(Sector, Vec3) state from Planet.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2675', {})
    source_symbols.upsert_source_slice(GODOT, 'N2675', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Planet'),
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
