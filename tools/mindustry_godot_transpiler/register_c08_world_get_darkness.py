"""World.getDarkness(int,int) (N2838, SLOT-B17).

World.getDarkness(int,int) is one of six methods of N2838 (research C8-40 SLOT-B17, canonical-only -- no /type/ source, nothing mirrors).

Frame: entity/file descriptor confirmed by main thread at numbering N2838; entities/files/callee results are descriptor values, no live entity is ported; no F1-F6, no twin-register. Generic lines already owned by other slices are descriptor results here, not re-claimed as exact_exprs.

FREE-check 6 steps at HEAD f7ee1a87 (2026-12-17): java_method full-form 0-hit, prefix hits only sibling overloads already ported (World.loadMap(Map) N2776; Control.playMap/playSector shorthand N2737), bare shorthand only other classes, distinctive body lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2838 free. No twin.

GD home per draft stem: SourceWorldState.gd in Java order. Canonical-only: no /type/ source, no mirror. Pins: border edgeBlend 2 with (2-edgeDst)*2 when edgeDst<=2 incl negative outside, limit-area edge uses limit rect, sector circle only preset-less with step/prev/next and noise precomputed, circleDst truncates toward zero and only positive raises dark, darkened tile data max last, all three legs max-combined.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/World.java'
PROOF = '/root/C08WorldGetDarknessProof'
OWNER = 'SourceWorldState.source_world_get_darkness_state'
PREFIX = 'source_world_get_darkness_state'
TESTS = ['test_c08_world_get_darkness_registration', 'test_all_c08_world_get_darkness_input_evidence_is_exact', 'test_world_get_darkness_state', 'test_reference_graph_and_actual_c08_world_get_darkness']
SLICE_SOURCES = ['core/src/mindustry/core/World.java']
EXACT_EXPRS = ['    public float getDarkness(int x, int y){', '        float dark = 0;', '        if(Vars.state.rules.borderDarkness){', '            int edgeBlend = 2;', '            if(!state.rules.limitMapArea){', '                edgeDst = Math.min(x, Math.min(y, Math.min(-(x - (tiles.width - 1)), -(y - (tiles.height - 1)))));', '                    Math.min(x - state.rules.limitX,', '                    Math.min(y - state.rules.limitY,', '                    Math.min(-(x - (state.rules.limitX + state.rules.limitWidth - 1)), -(y - (state.rules.limitY + state.rules.limitHeight - 1)))));', '            if(edgeDst <= edgeBlend){', '                dark = Math.max((edgeBlend - edgeDst) * (4f / edgeBlend), dark);', '        if(state.hasSector() && state.getSector().preset == null){', '            int circleBlend = 5;', '            float offset = state.getSector().rect.rotation + 90;', '            float angle = Angles.angle(x, y, tiles.width/2, tiles.height/2) + offset;', '            int sides = state.getSector().tile.corners.length;', '            float step = 360f / sides;', '            float prev = Mathf.round(angle, step);', '            float next = prev + step;', '            float length = state.getSector().getSize()/2f;', '            rawDst += Noise.noise(x, y, 11f, 7f) + Noise.noise(x, y, 22f, 15f);', '            int circleDst = (int)(rawDst - (length - circleBlend));', '            if(circleDst > 0){', '                dark = Math.max(circleDst, dark);', '        if(tile != null && tile.isDarkened()){', '            dark = Math.max(dark, tile.data);', '        return dark;']
JAVA_METHOD = 'World.getDarkness(int,int)'
JAVA_CLASS = 'mindustry.core.World'
DEFERRED = ['World.getDarkness(int,int) Windows Godot proof -- debt in GOAL.md section 5: the N2838 proof runs headless on Linux here and waits for a Windows Godot run.', 'World.getDarkness(int,int) FREE-check: FREE-check 6 steps at HEAD f7ee1a87 (2026-12-17): java_method full-form 0-hit, prefix hits only sibling overloads already ported (World.loadMap(Map) N2776; Control.playMap/playSector shorthand N2737), bare shorthand only other classes, distinctive body lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2838 free. No twin.', 'Frame: entity/file descriptor confirmed by main thread at numbering N2838; entities/files/callee results are descriptor values, no live entity is ported; no F1-F6, no twin-register. Canonical-only: no /type/ source, no mirror.', 'Generic lines owned by other slices are descriptor results only here, not re-claimed as exact_exprs.', 'GD home per draft stem: SourceWorldState.gd in Java order. Canonical-only: no /type/ source, no mirror.', 'World.getDarkness(int,int) live side effects are descriptor values only; no live entity/file object is ported, callee results precomputed.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'x': a('int', '    public float getDarkness(int x, int y){', 'Source-backed World.getDarkness(int,int) field x.'),
        'y': a('int', '    public float getDarkness(int x, int y){', 'Source-backed World.getDarkness(int,int) field y.'),
        'context': a('Dictionary', '        if(Vars.state.rules.borderDarkness){', 'Source-backed World.getDarkness(int,int) field context.'),
    }
    method_outputs = {
        'darkness': a('float', '        float dark = 0;', 'Source-backed World.getDarkness(int,int) field darkness.'),
        'edge_dst': a('Variant', '            int edgeDst;', 'Source-backed World.getDarkness(int,int) field edge_dst.'),
        'circle_dst': a('Variant', '            int circleDst = (int)(rawDst - (length - circleBlend));', 'Source-backed World.getDarkness(int,int) field circle_dst.'),
        'border_evaluated': a('bool', '        if(Vars.state.rules.borderDarkness){', 'Source-backed World.getDarkness(int,int) field border_evaluated.'),
        'sector_evaluated': a('bool', '        if(state.hasSector() && state.getSector().preset == null){', 'Source-backed World.getDarkness(int,int) field sector_evaluated.'),
        'tile_evaluated': a('bool', '        if(tile != null && tile.isDarkened()){', 'Source-backed World.getDarkness(int,int) field tile_evaluated.'),
    }
    return method_inputs, method_outputs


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
    entries = [('N2838', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2838', {})
    source_symbols.upsert_source_slice(GODOT, 'N2838', dict(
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
