"""Planet.updateBaseCoverage() register (N2704, bundled).

Planet.updateBaseCoverage() is one of the five bundled Sector adjacency + Planet
coverage/remove methods of N2704 (batch C8-45,
C8-34 SLOT-B4, Tier B, MIRROR).
Frame (draft C8-34 SLOT-B4): sector descriptors with precomputed tile_tiles/generate_enemy_base/has_enemy_base/preset fields; GD replays the exact float32 sum and clamp formula per sector and returns the assigned threats.

NOT a twin-register: java_method `Planet.updateBaseCoverage()` is 0-hit in
the ledger and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (main-thread FREE-check plus
body-literal check at HEAD 2de7d22b). One slice source
for the method itself: core/src/mindustry/type/Planet.java.

Bundled-slice note: this script registers ONLY
Planet.updateBaseCoverage(). The other four methods of N2704 (Sector.near(), Sector.near(Cons<Sector>), Sector.isNear(Sector), Planet.removeContent())
have their own register scripts and merge into the SAME
N2704 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in draft order. MIRROR: java_source is under /type/ for this owner, so after all five register scripts run, the merged contract keyed by the "; "-joined godot_owner is created manually (upsert_source_api_contract + shard rebuild, slices shard before contracts shard) -- it does not auto-generate from this script.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Planet.java'
JAVA_CLASS = 'mindustry.type.Planet'
PROOF = '/root/C08PlanetUpdateBaseCoverageProof'
OWNER = 'SourceContentRegistryRuntimeState.source_planet_update_base_coverage_state'
PREFIX = 'source_planet_update_base_coverage'
TESTS = ['test_c08_planet_update_base_coverage_registration', 'test_all_c08_planet_update_base_coverage_input_evidence_is_exact', 'test_planet_update_base_coverage_state', 'test_reference_graph_and_actual_c08_planet_update_base_coverage']
SLICE_SOURCES = ['core/src/mindustry/type/Planet.java']
EXACT_EXPRS = ['    public void updateBaseCoverage(){', '        for(Sector sector : sectors){', '            float sum = 1f;', '            for(Sector other : sector.near()){', '                if(other.generateEnemyBase){', '                    sum += 0.9f;', '            if(sector.hasEnemyBase()){', '                sum += 0.88f;', '            sector.threat = sector.preset == null || (!sector.preset.requireUnlock && sector.preset.difficulty == 0f) ?', '                Math.max(Math.min(sum / 5f, 1.2f), 0.3f) : //low threat sectors are pointless', '                Mathf.clamp(sector.preset.difficulty / 10f);']
JAVA_METHOD = 'Planet.updateBaseCoverage()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Planet.updateBaseCoverage() Windows Godot proof -- debt in GOAL.md section 5: the N2704 proof runs headless on Linux here and waits for a Windows Godot run.', 'Planet.updateBaseCoverage() is CLEAN, verified at HEAD 2de7d22b: java_method `Planet.updateBaseCoverage()` is 0-hit in the ledger, the distinctive decl/body lines are 0-hit in ledger exact_exprs (the only shared line in the bundle is the generic removeContent decl in N2688, a different class -- decl-share, not a twin), and the registry has 0 `source_planet_update_base_coverage` symbols before this slice. No twin-register needed.', 'Frame (C8-34 SLOT-B4): sector descriptors with precomputed tile_tiles/generate_enemy_base/has_enemy_base/preset fields; GD replays the exact float32 sum and clamp formula per sector and returns the assigned threats. GD returns the result in the Dictionary envelope and never mutates frame inputs.', 'TRAP (float32 + branch): sum starts at 1f, adds 0.9f per enemy-base neighbour and 0.88f for an own enemy base, all float32; the preset branch is taken exactly when preset != null and (requireUnlock or difficulty != 0), giving Mathf.clamp(difficulty / 10f) in [0, 1], else max(min(sum / 5f, 1.2f), 0.3f).', 'The other four methods of the N2704 bundle (Sector.near(), Sector.near(Cons<Sector>), Sector.isNear(Sector), Planet.removeContent()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Planet.updateBaseCoverage().', 'MIRROR: java_source is under /type/ for this owner, so after all five register scripts run, the merged contract keyed by the "; "-joined godot_owner is created manually (upsert_source_api_contract + shard rebuild, slices shard before contracts shard) -- it does not auto-generate from this script.']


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
        'sectors': a('Array', '        for(Sector sector : sectors){', 'Sector descriptors: tile_tiles, generate_enemy_base, has_enemy_base, preset_present, preset_require_unlock, preset_difficulty (precomputed).'),
    }
    method_outputs = {
        'threats': a('Array', '            sector.threat = sector.preset == null || (!sector.preset.requireUnlock && sector.preset.difficulty == 0f) ?', 'The threat value assigned to each sector, in sector order.'),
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
        ('N2704', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2704', {})
    source_symbols.upsert_source_slice(GODOT, 'N2704', dict(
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
