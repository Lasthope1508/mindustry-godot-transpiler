"""AttackIndicators.update() register (N2693, bundled).

AttackIndicators.update() (core/src/mindustry/game/AttackIndicators.java) is one of the five bundled
methods of N2693 (batch C8-43, C8-33 SLOT-B6, Tier B, CANONICAL-ONLY).
Frame (draft C8-33 SLOT-B6): indicators Array of packed longs (pos low 32 bits, float time bits high 32) plus pos_to_index Dictionary and precomputed Time.delta; duration 900, float32 time addition, unordered swap removal with reprocessing, stale-slot pos re-registration when the removed element was last (bug-faithful).

NOT a twin-register: java_method `AttackIndicators.update()` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs (generic clear/update declarations and the class line are decl-share with other methods, not twins), so the decl+body pair is clean. The registry has 0 `source_attack_indicators_update_state` symbols before this slice. No twin-register needed.
One slice source for the method itself: core/src/mindustry/game/AttackIndicators.java.

Bundled-slice note: this script registers ONLY AttackIndicators.update(). The other
four methods of N2693 (MapMarkers.add(int, ObjectiveMarker); MapMarkers.remove(int); AttackIndicators.add(int, int); AttackIndicators.clear()) have their own register scripts
and merge into the SAME N2693 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/AttackIndicators.java'
PROOF = '/root/C08AttackIndicatorsUpdateProof'
OWNER = 'SourceGameState.source_attack_indicators_update_state'
TESTS = ['test_c08_attack_indicators_update_registration', 'test_all_c08_attack_indicators_update_input_evidence_is_exact', 'test_attack_indicators_update_state', 'test_reference_graph_and_actual_c08_attack_indicators_update']
SLICE_SOURCES = ['core/src/mindustry/game/AttackIndicators.java']
EXACT_EXPRS = ['public class AttackIndicators{', '    public void update(){', '        long[] items = indicators.items;', '        for(int i = 0; i < indicators.size; i ++){', '            long l = items[i];', '            items[i] = l = Indicator.time(l, Indicator.time(l) + Time.delta);', '            if(Indicator.time(l) >= duration){', '                //remove the indicator as it has timed out, make sure to not skip the next one', '                indicators.removeIndex(i);', '                posToIndex.remove(Indicator.pos(l));', '                if(indicators.size > 0){', '                    //relocation of head to this new index', '                    posToIndex.put(Indicator.pos(items[i]), i);', '                i --;']
JAVA_METHOD = 'AttackIndicators.update()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['AttackIndicators.update() Windows Godot proof -- debt in GOAL.md section 5: the N2693 proof runs headless on Linux here and waits for a Windows Godot run.', 'AttackIndicators.update() is CLEAN, verified at HEAD c525235e: java_method `AttackIndicators.update()` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs (generic clear/update declarations and the class line are decl-share with other methods, not twins), so the decl+body pair is clean. The registry has 0 `source_attack_indicators_update_state` symbols before this slice. No twin-register needed.', 'Frame (C8-33 SLOT-B6): indicators Array of packed longs (pos low 32 bits, float time bits high 32) plus pos_to_index Dictionary and precomputed Time.delta; duration 900, float32 time addition, unordered swap removal with reprocessing, stale-slot pos re-registration when the removed element was last (bug-faithful).', 'The other four methods of the N2693 bundle (MapMarkers.add(int, ObjectiveMarker); MapMarkers.remove(int); AttackIndicators.add(int, int); AttackIndicators.clear()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY AttackIndicators.update().', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2693.']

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
        'indicators': a('Array', '        long[] items = indicators.items;', 'LongSeq frame of packed indicator longs; mutated in place.'),
        'pos_to_index': a('Dictionary', '                posToIndex.remove(Indicator.pos(l));', 'IntIntMap frame pos -> index; mutated in place.'),
        'delta': a('float', '            items[i] = l = Indicator.time(l, Indicator.time(l) + Time.delta);', 'Precomputed Time.delta, added in float32.'),
    }
    method_outputs = {
        'indicators': a('Array', '                indicators.removeIndex(i);', 'Same indicators Array with expired entries swap-removed.'),
        'pos_to_index': a('Dictionary', '                    posToIndex.put(Indicator.pos(items[i]), i);', 'Same pos_to_index Dictionary with relocations applied.'),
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
        ('N2693', OWNER, 'source_attack_indicators_update', JAVA_FILE, 'mindustry.game.AttackIndicators', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed AttackIndicators.update() state from AttackIndicators.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed AttackIndicators.update() state from AttackIndicators.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2693', {})
    source_symbols.upsert_source_slice(GODOT, 'N2693', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.AttackIndicators'),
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
