"""ErekirTechTree.rebalanceBullet(BulletType) register (N2724, bundled).

ErekirTechTree.rebalanceBullet(BulletType) is one of the six bundled type/content seq + Planet rules/sector methods of N2724 (batch C8-49, C8-35 SLOT-B10, Tier B, MIRROR).
Frame (draft C8-35 SLOT-B10): the static balanced IntSet contents as an id Array, the bullet id and its damage; GD adds the id if absent and scales damage by 0.75 in float32 only on first sighting. The live BulletType is never in the frame.

NOT a twin-register: java_method `ErekirTechTree.rebalanceBullet(BulletType)` is 0-hit in
the ledger and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (FREE-check at HEAD 34b9eacc). One slice source
for the method itself: core/src/mindustry/content/ErekirTechTree.java.

Bundled-slice note: this script registers ONLY
ErekirTechTree.rebalanceBullet(BulletType). The other five methods of N2724 (ItemSeq.each(ItemConsumer), ItemSeq.add(ItemModule), PayloadSeq.removeAll(Boolf<UnlockableContent>), Planet.applyRules(Rules, boolean), Planet.getSector(Ray, float))
have their own register scripts and merge into the SAME
N2724 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in draft order. MIRROR: the bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the "; "-joined godot_owner of ALL bundle owners (including the content/ owner) is created manually (upsert_source_api_contract + shard rebuild, slices shard before contracts shard) -- it does not auto-generate from this script.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/content/ErekirTechTree.java'
JAVA_CLASS = 'mindustry.content.ErekirTechTree'
PROOF = '/root/C08ErekirTechTreeRebalanceBulletProof'
OWNER = 'SourceTechTreeState.source_erekir_tech_tree_rebalance_bullet_state'
PREFIX = 'source_erekir_tech_tree_rebalance_bullet'
TESTS = ['test_c08_erekir_tech_tree_rebalance_bullet_registration', 'test_all_c08_erekir_tech_tree_rebalance_bullet_input_evidence_is_exact', 'test_erekir_tech_tree_rebalance_bullet_state', 'test_reference_graph_and_actual_c08_erekir_tech_tree_rebalance_bullet']
SLICE_SOURCES = ['core/src/mindustry/content/ErekirTechTree.java']
EXACT_EXPRS = ['    static void rebalanceBullet(BulletType bullet){', '        if(balanced.add(bullet.id)){', '            bullet.damage *= 0.75f;']
JAVA_METHOD = 'ErekirTechTree.rebalanceBullet(BulletType)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ErekirTechTree.rebalanceBullet(BulletType) Windows Godot proof -- debt in GOAL.md section 5: the N2724 proof runs headless on Linux here and waits for a Windows Godot run.', 'ErekirTechTree.rebalanceBullet(BulletType) is CLEAN, verified at HEAD 34b9eacc: java_method `ErekirTechTree.rebalanceBullet(BulletType)` is 0-hit in the ledger (exact, shorthand and raw-type forms), the distinctive decl/body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_erekir_tech_tree_rebalance_bullet` symbols before this slice. No twin-register needed.', 'Frame (C8-35 SLOT-B10): the static balanced IntSet contents as an id Array, the bullet id and its damage; GD adds the id if absent and scales damage by 0.75 in float32 only on first sighting. The live BulletType is never in the frame. GD returns the result in the Dictionary envelope and never mutates frame inputs.', 'TRAP (once per bullet id): a second call with the same id leaves damage untouched -- the scaling never compounds.', 'TRAP (float32): damage is a Java float, so the product narrows through float32.', 'The other five methods of the N2724 bundle (ItemSeq.each(ItemConsumer), ItemSeq.add(ItemModule), PayloadSeq.removeAll(Boolf<UnlockableContent>), Planet.applyRules(Rules, boolean), Planet.getSector(Ray, float)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY ErekirTechTree.rebalanceBullet(BulletType).', 'MIRROR: the bundle java_source contains /type/, so after all six register scripts run, the merged contract keyed by the "; "-joined godot_owner of ALL bundle owners (including the content/ ErekirTechTree owner) is created manually (upsert_source_api_contract + shard rebuild, slices shard before contracts shard) -- it does not auto-generate from this script.']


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
        'balanced': a('Array', '        if(balanced.add(bullet.id)){', 'The static balanced IntSet contents as an Array of bullet ids.'),
        'bullet_id': a('int', '        if(balanced.add(bullet.id)){', 'The bullet.id tested against the balanced set.'),
        'damage': a('float', '            bullet.damage *= 0.75f;', 'The bullet.damage before the possible scaling.'),
    }
    method_outputs = {
        'balanced': a('Array', '        if(balanced.add(bullet.id)){', 'The balanced set contents after the add attempt.'),
        'damage': a('float', '            bullet.damage *= 0.75f;', 'The damage, scaled by 0.75 in float32 only when the id was newly added.'),
        'added': a('bool', '        if(balanced.add(bullet.id)){', 'True exactly when IntSet.add inserted the id (first sighting).'),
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
        ('N2724', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2724', {})
    source_symbols.upsert_source_slice(GODOT, 'N2724', dict(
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
