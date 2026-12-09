"""Difficulty.info() (N2646, bundled).

Difficulty.info() (core/src/mindustry/game/Difficulty.java) is one of the three
bundled methods of N2646 (batch C8-34,
C8-29 SLOT-B13, Tier B, the
game compute singles x3 bundle bundles into 1 slice
number: same frame style, canonical-only
java_source; N2646 ports Schematic.powerConsumption(), Schematic.hasCore(), Difficulty.info()):
    public String info(){
        String res =
        (enemyHealthMultiplier == 1f ? "" : Core.bundle.format("difficulty.enemyHealthMultiplier", percentStat(enemyHealthMultiplier)) + "\n") +
        (enemySpawnMultiplier == 1f ? "" : Core.bundle.format("difficulty.enemySpawnMultiplier", percentStat(enemySpawnMultiplier)) + "\n") +
        (waveTimeMultiplier == 1f ? "" : Core.bundle.format("difficulty.waveTimeMultiplier", percentStatNeg(waveTimeMultiplier)) + "\n");

        return res.isEmpty() ? Core.bundle.get("difficulty.nomodifiers") : res;

Bundled-slice note: this script registers ONLY
the Difficulty.info(). The other two methods have
their own register scripts and merge into the
SAME N2646 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N1999 precedent); the merge
is idempotent and order preserving, so the scripts
run in draft order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Difficulty.java'
PROOF = '/root/C08DifficultyInfoProof'
OWNER = 'SourceGameState.source_difficulty_info_state'
TESTS = ['test_c08_difficulty_info_registration', 'test_all_c08_difficulty_info_input_evidence_is_exact', 'test_difficulty_info_state', 'test_reference_graph_and_actual_c08_difficulty_info']
# The slice sources the N2646 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/game/Difficulty.java',
]
EXACT_EXPRS = ['    public String info(){', '        (enemyHealthMultiplier == 1f ? "" : Core.bundle.format("difficulty.enemyHealthMultiplier", percentStat(enemyHealthMultiplier)) + "\\n") +', '        return res.isEmpty() ? Core.bundle.get("difficulty.nomodifiers") : res;', 'public enum Difficulty{']
JAVA_METHOD = 'Difficulty.info()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['Difficulty.info() Windows Godot proof -- debt in GOAL.md section 5: the N2646 proof runs headless on Linux here and waits for a Windows Godot run.', 'Difficulty.info() is CLEAN, verified by the main thread (2026-12-09), no twin-register needed: java_method `Difficulty.info()` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_difficulty_info_state` symbols before this slice. No GD function computes this yet.', 'The other two N2646 methods (Schematic.powerConsumption(), Schematic.hasCore()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Difficulty.info().', 'The frame hands the three multipliers plus the precomputed bundle.format line texts (one per multiplier) and the precomputed "difficulty.nomodifiers" text; GD includes a line only when its multiplier differs from 1.0, appends a trailing newline per line, and falls back to the nomodifiers text when no line applies. percentStat/percentStatNeg are already ported as GD functions in SourceGameState.gd (N2634); the bundle.format step itself is frame-side, so info() takes the precomputed line texts.', 'Difficulty.localized() is already ported (N2634) and is NOT a candidate here; info() does not call localized().']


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
        'enemy_health_multiplier': a('float', "enemyHealthMultiplier == 1f", "The enemy health multiplier (Difficulty.java:23-30)."),
        'enemy_spawn_multiplier': a('float', "enemySpawnMultiplier == 1f", "The enemy spawn multiplier (Difficulty.java:23-30)."),
        'wave_time_multiplier': a('float', "waveTimeMultiplier == 1f", "The wave time multiplier (Difficulty.java:23-30)."),
        'health_line': a('String', 'Core.bundle.format("difficulty.enemyHealthMultiplier", percentStat(enemyHealthMultiplier))', "The precomputed bundle.format line for the enemy health multiplier (Difficulty.java:23-30)."),
        'spawn_line': a('String', 'Core.bundle.format("difficulty.enemySpawnMultiplier", percentStat(enemySpawnMultiplier))', "The precomputed bundle.format line for the enemy spawn multiplier (Difficulty.java:23-30)."),
        'wave_line': a('String', 'Core.bundle.format("difficulty.waveTimeMultiplier", percentStatNeg(waveTimeMultiplier))', "The precomputed bundle.format line for the wave time multiplier (Difficulty.java:23-30)."),
        'nomodifiers_text': a('String', 'Core.bundle.get("difficulty.nomodifiers")', "The precomputed \"difficulty.nomodifiers\" bundle text (Difficulty.java:23-30).")
    }
    method_outputs = {
        'info': a('String', '        return res.isEmpty() ? Core.bundle.get("difficulty.nomodifiers") : res;', "The difficulty info text: one formatted line per non-1.0 multiplier with a trailing newline each, or the nomodifiers text when empty (Difficulty.java:23-30).")
    }
    return method_inputs, method_outputs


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
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2646', OWNER, 'source_difficulty_info', JAVA_FILE, 'mindustry.game.Difficulty', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Difficulty.info() state from core/src/mindustry/game/Difficulty.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Difficulty.info() state from core/src/mindustry/game/Difficulty.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2646', {})
    source_symbols.upsert_source_slice(GODOT, 'N2646', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.Difficulty'),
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
