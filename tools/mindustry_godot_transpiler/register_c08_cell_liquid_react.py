"""CellLiquid.react(Liquid, float, Tile, float, float) register (N2685, bundled).

CellLiquid.react(Liquid, float, Tile, float, float) (CellLiquid.java:95-100) is one of the six
bundled Sector items + react + clear methods of N2685 (batch C8-41, C8-33
SLOT-B1, Tier B, MIRROR).
Frame (draft C8-33 SLOT-B1): the other liquid and spreadTarget name descriptors (identity compared by name, null spreadTarget never matches), amount, tile presence and position.

NOT a twin-register: java_method `CellLiquid.react(Liquid, float, Tile, float, float)` is 0-hit in
the ledger and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (main-thread FREE-check plus
body-literal check at HEAD 3a35b798; only generic
fragments are shared with other methods, and the
decl+body pair decides). One slice source for the method
itself: core/src/mindustry/type/CellLiquid.java.

Bundled-slice note: this script registers ONLY
CellLiquid.react(Liquid, float, Tile, float, float). The other five methods of N2685 (Sector.removeItems(ItemSeq), Sector.removeItem(Item, int), Sector.addItems(ItemSeq), ItemSeq.clear(), Liquid.react(Liquid, float, Tile, float, float))
have their own register scripts and merge into the SAME
N2685 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in draft order. MIRROR:
java_source is under /type/, so after all six register
scripts run, the merged contract keyed by the
"; "-joined godot_owner is created manually
(upsert_source_api_contract + shard rebuild, slices
shard before contracts shard) -- it does not
auto-generate from this script.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/CellLiquid.java'
PROOF = '/root/C08CellLiquidReactProof'
OWNER = 'SourceContentRegistryRuntimeState.source_cell_liquid_react_state'
TESTS = ['test_c08_cell_liquid_react_registration', 'test_all_c08_cell_liquid_react_input_evidence_is_exact', 'test_cell_liquid_react_state', 'test_reference_graph_and_actual_c08_cell_liquid_react']
SLICE_SOURCES = ['core/src/mindustry/type/CellLiquid.java']
EXACT_EXPRS = ['    public float react(Liquid other, float amount, Tile tile, float x, float y){', '        if(other == spreadTarget){', '            return amount;', '        return 0f;', 'public class CellLiquid extends Liquid{']
JAVA_METHOD = 'CellLiquid.react(Liquid, float, Tile, float, float)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['CellLiquid.react(Liquid, float, Tile, float, float) Windows Godot proof -- debt in GOAL.md section 5: the N2685 proof runs headless on Linux here and waits for a Windows Godot run.', 'CellLiquid.react(Liquid, float, Tile, float, float) is CLEAN, verified at HEAD 3a35b798: java_method `CellLiquid.react(Liquid, float, Tile, float, float)` is 0-hit in the ledger, the distinctive decl/body lines are 0-hit in ledger exact_exprs (only generic fragments shared with other methods, decl+body pair decides), and the registry has 0 `source_cell_liquid_react` symbols before this slice. No twin-register needed.', 'Frame (C8-33 SLOT-B1): the other liquid and spreadTarget name descriptors (identity compared by name, null spreadTarget never matches), amount, tile presence and position. VOID/float in Java as declared; GD returns the new state in the Dictionary envelope and never mutates frame inputs.', 'TRAP: a matching amount returns unchanged including its zero sign; a mismatch returns positive 0f.', 'The other five methods of the N2685 bundle (Sector.removeItems(ItemSeq), Sector.removeItem(Item, int), Sector.addItems(ItemSeq), ItemSeq.clear(), Liquid.react(Liquid, float, Tile, float, float)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY CellLiquid.react(Liquid, float, Tile, float, float).', 'Sixth of the six N2685 bundled methods, after the Liquid.react base; the GD function sits before source_map_locales_copy_state.', 'MIRROR bundle (java_source under /type/): the merged contract keyed by the "; "-joined godot_owner is created manually after all six register scripts run (upsert_source_api_contract + shard rebuild, slices shard before contracts shard); the individual contracts stay canonical-only.']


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
        'other_name': a('String', '    public float react(Liquid other, float amount, Tile tile, float x, float y){', 'The other liquid name descriptor (CellLiquid.java:95): compared by identity against spreadTarget, modeled as name equality.'),
        'spread_target_name': a('Variant', '    public @Nullable Liquid spreadTarget;', 'The spreadTarget field name descriptor (CellLiquid.java:24), null when unset -- no other name matches null.'),
        'amount': a('float', '    public float react(Liquid other, float amount, Tile tile, float x, float y){', 'The amount argument (CellLiquid.java:95): returned unchanged on a match, including negative and negative-zero amounts.'),
        'tile_present': a('bool', '    public float react(Liquid other, float amount, Tile tile, float x, float y){', 'The precomputed tile presence (CellLiquid.java:95): the live Tile is never carried into the frame.'),
        'x': a('float', '    public float react(Liquid other, float amount, Tile tile, float x, float y){', 'The x argument (CellLiquid.java:95): ignored by react.'),
        'y': a('float', '    public float react(Liquid other, float amount, Tile tile, float x, float y){', 'The y argument (CellLiquid.java:95): ignored by react.'),
    }
    method_outputs = {
        'react': a('float', '            return amount;', 'The react result (CellLiquid.java:97-99): the amount unchanged on a spreadTarget match, else positive 0f.'),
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
        ('N2685', OWNER, 'source_cell_liquid_react', JAVA_FILE, 'mindustry.type.CellLiquid', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed CellLiquid.react(Liquid, float, Tile, float, float) state from CellLiquid.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed CellLiquid.react(Liquid, float, Tile, float, float) state from CellLiquid.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2685', {})
    source_symbols.upsert_source_slice(GODOT, 'N2685', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.CellLiquid'),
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
