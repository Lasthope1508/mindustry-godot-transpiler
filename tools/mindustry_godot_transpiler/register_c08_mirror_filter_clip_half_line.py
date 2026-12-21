"""MirrorFilter.clipHalfLine(Vec2,float,float,float,float) register (N2872, bundled).

MirrorFilter.clipHalfLine(Vec2,float,float,float,float) is one of the five methods of N2872 (research C8-42 SLOT-B5, Tier B, canonical-only): DistortFilter.apply(GenerateInput); MirrorFilter.mirror(int,int,Vec2,float,float,float,float); MirrorFilter.clipHalfLine(Vec2,float,float,float,float); ScatterFilter.apply(GenerateInput); SerpuloPlanetGenerator.getColor(Vec3,Color).
Frame/twin-register approved by Lasthope 2026-12-21. twin-register approved by Lasthope 2026-12-21: decl + v.scl line are exact_exprs of original owner N2670 (unregistered helper ride-along there) and are NOT re-claimed in N2872; EXACT_EXPRS is empty for this method.
FREE-check at HEAD 92e95592: java_method exact/prefix 0-hit for all five B5 methods, body literals free except twin/shared-owned lines (N2670 apply decl + mirror/clip bodies, N2785/N2748 Scatter assignment lines, N2787 getColor decl/out.set), registry stems and GD symbols 0-hit, planned files absent, N2872 free, ledger 2335 / registry 23111 before slice.
Bundled-slice note: five register scripts merge into the SAME N2872 ledger entry (combined fields joined with '; '); merge idempotent and order preserving. DistortFilter.apply (non-empty exact) registers first.
Canonical-only: no /type/ in bundle java_source, no mirror contract.
GD home SourceGenerateFilterState, Java order within the home file.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/filters/MirrorFilter.java'
PROOF = '/root/C08MirrorFilterClipHalfLineProof'
OWNER = 'SourceGenerateFilterState.source_mirror_filter_clip_half_line_state'
PREFIX = 'source_mirror_filter_clip_half_line_state'
TESTS = ['test_c08_mirror_filter_clip_half_line_registration', 'test_all_c08_mirror_filter_clip_half_line_input_evidence_is_exact', 'test_mirror_filter_clip_half_line_state', 'test_reference_graph_and_actual_c08_mirror_filter_clip_half_line']
SLICE_SOURCES = ['core/src/mindustry/maps/filters/MirrorFilter.java']
EXACT_EXPRS = []
JAVA_METHOD = 'MirrorFilter.clipHalfLine(Vec2,float,float,float,float)'
JAVA_CLASS = 'mindustry.maps.filters.MirrorFilter'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['MirrorFilter.clipHalfLine(Vec2,float,float,float,float) Windows Godot proof -- debt in GOAL.md section 5: the N2872 proof runs headless on Linux here and waits for a Windows Godot run.', 'twin-register approved by Lasthope 2026-12-21: decl + v.scl line are exact_exprs of original owner N2670 (unregistered helper ride-along there) and are NOT re-claimed in N2872; EXACT_EXPRS is empty for this method.', 'Frame/twin-register approved by Lasthope 2026-12-21 (research C8-42 SLOT-B5, Tier B, canonical-only).', 'Bundled-slice note: the five N2872 methods (DistortFilter.apply(GenerateInput); MirrorFilter.mirror(int,int,Vec2,float,float,float,float); MirrorFilter.clipHalfLine(Vec2,float,float,float,float); ScatterFilter.apply(GenerateInput); SerpuloPlanetGenerator.getColor(Vec3,Color)) have their own register scripts merging into the SAME N2872 ledger entry; merge idempotent and order preserving. DistortFilter.apply has non-empty EXACT_EXPRS and registers first so the empty-exact twin methods can follow.', 'Canonical-only: bundle java_source (maps/filters, maps/planet) contains no /type/, so no merged contract is hand-added to the type JSONs.', 'Sign-selected bounds (negative zero takes the max bound), abs ratios, Math.max with NaN propagation, reciprocal scale; zero vector gives infinite scale and NaN components.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'vx': a('float', '    void clipHalfLine(Vec2 v, float xmin, float ymin, float xmax, float ymax){', 'Vector x, scaled in Java.'),
        'vy': a('float', '    void clipHalfLine(Vec2 v, float xmin, float ymin, float xmax, float ymax){', 'Vector y, scaled in Java.'),
        'xmin': a('float', '        v.scl(1f / Math.max(Math.abs(v.x < 0 ? v.x / xmin : v.x / xmax), Math.abs(v.y < 0 ? v.y / ymin : v.y / ymax)));', 'Left bound, used only when vx < 0.'),
        'ymin': a('float', '        v.scl(1f / Math.max(Math.abs(v.x < 0 ? v.x / xmin : v.x / xmax), Math.abs(v.y < 0 ? v.y / ymin : v.y / ymax)));', 'Bottom bound, used only when vy < 0.'),
        'xmax': a('float', '        v.scl(1f / Math.max(Math.abs(v.x < 0 ? v.x / xmin : v.x / xmax), Math.abs(v.y < 0 ? v.y / ymin : v.y / ymax)));', 'Right bound, used when vx >= 0.'),
        'ymax': a('float', '        v.scl(1f / Math.max(Math.abs(v.x < 0 ? v.x / xmin : v.x / xmax), Math.abs(v.y < 0 ? v.y / ymin : v.y / ymax)));', 'Top bound, used when vy >= 0.')
    }
    method_outputs = {
        'v': a('Vector2', '        v.scl(1f / Math.max(Math.abs(v.x < 0 ? v.x / xmin : v.x / xmax), Math.abs(v.y < 0 ? v.y / ymin : v.y / ymax)));', 'Scaled vector meeting the clipping rectangle.'),
        'scale': a('float', '        v.scl(1f / Math.max(Math.abs(v.x < 0 ? v.x / xmin : v.x / xmax), Math.abs(v.y < 0 ? v.y / ymin : v.y / ymax)));', 'Reciprocal of the max absolute ratio; Math.max NaN propagates.'),
        'x_ratio': a('float', '        v.scl(1f / Math.max(Math.abs(v.x < 0 ? v.x / xmin : v.x / xmax), Math.abs(v.y < 0 ? v.y / ymin : v.y / ymax)));', 'Signed x ratio before abs.'),
        'y_ratio': a('float', '        v.scl(1f / Math.max(Math.abs(v.x < 0 ? v.x / xmin : v.x / xmax), Math.abs(v.y < 0 ? v.y / ymin : v.y / ymax)));', 'Signed y ratio before abs.')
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
    entries = [
        ('N2872', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2872', {})
    source_symbols.upsert_source_slice(GODOT, 'N2872', dict(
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
