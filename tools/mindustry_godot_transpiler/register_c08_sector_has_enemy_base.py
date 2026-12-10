"""Register Sector.hasEnemyBase() (N2673, bundled).

Sector.hasEnemyBase() (Sector.java:144-146) is one of the five bundled
methods of N2673 (batch C8-39, C8-32 SLOT-B4, Tier B, MIRROR):
    public boolean hasEnemyBase(){
        return ((generateEnemyBase && preset == null) || (preset != null && preset.captureWave == 0)) && (save == null || info.attack || !hasBase());
on `public class Sector{` (Sector.java:23). Frame (draft C8-32
SLOT-B4): an enemy base is generated with no preset, or the preset captureWave is 0; and either there is no save, the info records an attack, or the player has no base here (the N2672 hasBase, fed its five frame bools). The live Sector, SectorPreset and SectorInfo are never carried into the frame.

NOT a twin-register: java_method `Sector.hasEnemyBase()` is 0-hit in the ledger
and every distinctive body line is 0-hit in ledger exact_exprs
(main-thread FREE-check plus body-literal check at HEAD b94beaae);
the class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/type/Sector.java.

Bundled-slice note: this script registers ONLY Sector.hasEnemyBase(). The other
four methods of N2673 (Sector.unlocked(), Sector.isShielded(), Sector.locked(), Sector.items()) have their own register scripts
and merge into the SAME N2673 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in Java order. MIRROR: java_source is under /type/, so
after all five register scripts run, the merged contract keyed by
the "; "-joined godot_owner is created manually
(upsert_source_api_contract + shard rebuild, slices shard before
contracts shard) -- it does not auto-generate from this script.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Sector.java'
PROOF = '/root/C08SectorHasEnemyBaseProof'
OWNER = 'SourceContentRegistryRuntimeState.source_sector_has_enemy_base_state'
TESTS = ['test_c08_sector_has_enemy_base_registration', 'test_all_c08_sector_has_enemy_base_input_evidence_is_exact', 'test_sector_has_enemy_base_state', 'test_reference_graph_and_actual_c08_sector_has_enemy_base']
SLICE_SOURCES = ['core/src/mindustry/type/Sector.java']
EXACT_EXPRS = ['    public boolean hasEnemyBase(){', '        return ((generateEnemyBase && preset == null) || (preset != null && preset.captureWave == 0)) && (save == null || info.attack || !hasBase());', 'public class Sector{']
JAVA_METHOD = 'Sector.hasEnemyBase()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Sector.hasEnemyBase() Windows Godot proof -- debt in GOAL.md section 5: the N2673 proof runs headless on Linux here and waits for a Windows Godot run.', 'Sector.hasEnemyBase() is CLEAN, verified at HEAD b94beaae: java_method `Sector.hasEnemyBase()` is 0-hit in the ledger, every distinctive body line is 0-hit in ledger exact_exprs, and the registry has 0 `source_sector_has_enemy_base` symbols before this slice. No twin-register needed.', 'Frame (C8-32 SLOT-B4): an enemy base is generated with no preset, or the preset captureWave is 0; and either there is no save, the info records an attack, or the player has no base here (the N2672 hasBase, fed its five frame bools). The live Sector, SectorPreset and SectorInfo are never carried into the frame.', 'Sector.hasEnemyBase() calls hasBase() (ported in N2672 as source_sector_has_base_state, call-shared with its five frame bools, not re-registered); the grouping mirrors Java exactly -- the preset test flips sign between the generation legs.', 'The other four methods of the N2673 bundle (Sector.unlocked(), Sector.isShielded(), Sector.locked(), Sector.items()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Sector.hasEnemyBase().', 'MIRROR bundle (java_source under /type/): the merged contract keyed by the "; "-joined godot_owner is created manually after all five register scripts run (upsert_source_api_contract + shard rebuild, slices shard before contracts shard); the individual contracts stay canonical-only.']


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
        'generate_enemy_base': a('bool', '        return ((generateEnemyBase && preset == null) || (preset != null && preset.captureWave == 0)) && (save == null || info.attack || !hasBase());', 'The precomputed generateEnemyBase bool (Sector.java:145): whether an enemy base is generated here (field `generateEnemyBase`, Sector.java:39).'),
        'preset_present': a('bool', '        return ((generateEnemyBase && preset == null) || (preset != null && preset.captureWave == 0)) && (save == null || info.attack || !hasBase());', 'The precomputed presence bool preset != null (Sector.java:145): whether this sector has a preset (field `preset`, @Nullable, Sector.java:33); the test flips sign between the two generation legs. The live SectorPreset is never carried into the frame.'),
        'preset_capture_wave': a('int', '        return ((generateEnemyBase && preset == null) || (preset != null && preset.captureWave == 0)) && (save == null || info.attack || !hasBase());', 'The precomputed preset.captureWave int (Sector.java:145): the preset capture wave (SectorPreset.captureWave, SectorPreset.java:18); only the == 0 test is read.'),
        'save_present': a('bool', '        return ((generateEnemyBase && preset == null) || (preset != null && preset.captureWave == 0)) && (save == null || info.attack || !hasBase());', 'The precomputed presence bool save != null (Sector.java:145, negated as save == null, and read by the N2672 hasBase callee): whether this sector has a save slot (field `save`, @Nullable, Sector.java:32). The SaveSlot itself is never carried into the frame.'),
        'info_attack': a('bool', '        return ((generateEnemyBase && preset == null) || (preset != null && preset.captureWave == 0)) && (save == null || info.attack || !hasBase());', 'The precomputed info.attack bool (Sector.java:145): whether the sector info records an attack. The live SectorInfo is never carried into the frame.'),
        'info_has_core': a('bool', '        return save != null && info.hasCore && !(Vars.state.isGame() && Vars.state.rules.sector == this && state.gameOver);', 'The precomputed info.hasCore bool (Sector.java:136, read by the N2672 hasBase callee): whether the sector info records a core. The live SectorInfo is never carried into the frame.'),
        'is_game': a('bool', '        return save != null && info.hasCore && !(Vars.state.isGame() && Vars.state.rules.sector == this && state.gameOver);', 'The precomputed Vars.state.isGame() bool (Sector.java:136, read by the N2672 hasBase callee): whether a game is running. The live GameState is never carried into the frame.'),
        'rules_sector_is_this': a('bool', '        return save != null && info.hasCore && !(Vars.state.isGame() && Vars.state.rules.sector == this && state.gameOver);', 'The precomputed identity bool Vars.state.rules.sector == this (Sector.java:136, read by the N2672 hasBase callee): whether the running game rules point at this sector.'),
        'game_over': a('bool', '        return save != null && info.hasCore && !(Vars.state.isGame() && Vars.state.rules.sector == this && state.gameOver);', 'The precomputed state.gameOver bool (Sector.java:136, read by the N2672 hasBase callee): whether the running game is over.'),
    }
    method_outputs = {
        'has_enemy_base': a('bool', '        return ((generateEnemyBase && preset == null) || (preset != null && preset.captureWave == 0)) && (save == null || info.attack || !hasBase());', 'The has_enemy_base output (Sector.java:144-146).'),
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
        ('N2673', OWNER, 'source_sector_has_enemy_base', JAVA_FILE, 'mindustry.type.Sector', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Sector.hasEnemyBase() state from Sector.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Sector.hasEnemyBase() state from Sector.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2673', {})
    source_symbols.upsert_source_slice(GODOT, 'N2673', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Sector'),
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
