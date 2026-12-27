"""MirrorFilter.draw(Image) register (N2923, C8-51 SLOT-X1, canonical-only maps/, closes maps with N2923). Presentation-descriptor frame. Semantics: super.draw(image) is the empty GenerateFilter.draw body, so a null image does not throw there and only explodes at image.getWidth(); imageGetWidth/imageGetHeight are float halves, size is Math.max of them (NaN propagates); Scaling.fit.apply(drawable min width/height, imageGetWidth, imageGetHeight) computes for real per arc Scaling (targetRatio vs sourceRatio picks the scale, result in the shared enum temp Vec2 overwritten by later applies, zero min size yields Inf scale and NaN temp with no guard); a null drawable explodes at getMinWidth after size is computed. Tmp.v1.trns(angle - 90, size) in degrees (angle int minus 90), clipHalfLine(Tmp.v1, -vsize.x, -vsize.y, vsize.x, vsize.y) callee N2872 mutates v1 in place, Tmp.v2 is the negation, then both add the image center (imageGetWidth + image.x, imageGetHeight + image.y, image.x/y read after the clip). Finally Lines.stroke(Scl.scl(3f), Pal.accent), Lines.line(v1, v2), Draw.reset() in that order; any throw before the reset skips it, leaving stroke/color state. Tmp.v1/v2 are shared statics: final values pinned, early throws keep the before values. FREE-check at HEAD 77a58cb8: java_method exact/prefix/shorthand 0-hit, declaration and every body literal 0-hit in exact_exprs (including the generic reset line, claimed here since unowned), registry stem and GD symbol 0-hit, planned register/test/proof files absent, N2923 free in ledger/GOAL/registry/git log, ledger 2386 / registry 24921 before slice. Canonical-only: maps/filters has no /type/ segment, no mirror contract hand-added (batch mirror comes from other slots, main thread runs it at batch end)."""

import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/filters/MirrorFilter.java'
PROOF = '/root/C08MirrorFilterDrawProof'
OWNER = 'SourceGenerateFilterState.source_mirror_filter_draw_state'
PREFIX = 'source_mirror_filter_draw_state'
TESTS = ['test_c08_mirror_filter_draw_registration', 'test_all_c08_mirror_filter_draw_input_evidence_is_exact', 'test_mirror_filter_draw_state', 'test_reference_graph_and_actual_c08_mirror_filter_draw']
SLICE_SOURCES = ['core/src/mindustry/maps/filters/MirrorFilter.java']
EXACT_EXPRS = ['    public void draw(Image image){', '        super.draw(image);', '        float imageGetWidth = image.getWidth()/2f;', '        float imageGetHeight = image.getHeight()/2f;', '        float size = Math.max(imageGetWidth, imageGetHeight);', '        Vec2 vsize = Scaling.fit.apply(image.getDrawable().getMinWidth(), image.getDrawable().getMinHeight(), imageGetWidth, imageGetHeight);', '        Tmp.v1.trns(angle - 90, size);', '        clipHalfLine(Tmp.v1, -vsize.x, -vsize.y, vsize.x, vsize.y);', '        Tmp.v2.set(Tmp.v1).scl(-1f); //opposite of v1', '        Tmp.v1.add(imageGetWidth + image.x, imageGetHeight + image.y);', '        Tmp.v2.add(imageGetWidth + image.x, imageGetHeight + image.y);', '        Lines.stroke(Scl.scl(3f), Pal.accent);', '        Lines.line(Tmp.v1.x, Tmp.v1.y, Tmp.v2.x, Tmp.v2.y);', '        Draw.reset();']
JAVA_METHOD = 'MirrorFilter.draw(Image)'
JAVA_CLASS = 'mindustry.maps.filters.MirrorFilter'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['MirrorFilter.draw(Image) Windows Godot proof -- debt in GOAL.md section 5: the N2923 proof runs headless on Linux here and waits for a Windows Godot run.', 'Presentation-descriptor frame (main-thread confirmed precedent): super.draw empty body, Scaling.fit computed for real per arc, clipHalfLine callee N2872, Lines/Draw ops descriptor; Scl.scl(3f) result and Pal.accent carried as descriptor values.', 'Semantics: null image passes the empty super draw and explodes at getWidth with Tmp.v1/v2 untouched; null drawable explodes at getMinWidth after size; zero drawable min size yields NaN vsize and NaN endpoints yet stroke/line/reset still run; stroke or line throw skips Draw.reset.', 'Canonical-only: maps/filters has no /type/ segment, no mirror contract hand-added for this slice; batch mirror comes from other C8-51 slots and runs at batch end by the main thread.', 'FREE-check at HEAD 77a58cb8: java_method exact/prefix/shorthand 0-hit, declaration and body literals 0-hit in exact_exprs, registry stem and GD symbol 0-hit, planned files absent, N2923 free in ledger/GOAL/registry/git log, ledger 2386 / registry 24921 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'image_null': a('bool', '        float imageGetWidth = image.getWidth()/2f;', 'True for a null image; the empty super draw passes and getWidth throws.'),
        'image_width': a('float', '        float imageGetWidth = image.getWidth()/2f;', 'Image width halved into imageGetWidth.'),
        'image_height': a('float', '        float imageGetHeight = image.getHeight()/2f;', 'Image height halved into imageGetHeight.'),
        'drawable_null': a('bool', '        Vec2 vsize = Scaling.fit.apply(image.getDrawable().getMinWidth(), image.getDrawable().getMinHeight(), imageGetWidth, imageGetHeight);', 'True for a null drawable; getMinWidth throws after size is computed.'),
        'drawable_min_width': a('float', '        Vec2 vsize = Scaling.fit.apply(image.getDrawable().getMinWidth(), image.getDrawable().getMinHeight(), imageGetWidth, imageGetHeight);', 'Drawable min width, Scaling.fit source width.'),
        'drawable_min_height': a('float', '        Vec2 vsize = Scaling.fit.apply(image.getDrawable().getMinWidth(), image.getDrawable().getMinHeight(), imageGetWidth, imageGetHeight);', 'Drawable min height, Scaling.fit source height.'),
        'angle': a('int', '        Tmp.v1.trns(angle - 90, size);', 'Mirror angle field; trns uses angle - 90 degrees.'),
        'image_x': a('float', '        Tmp.v1.add(imageGetWidth + image.x, imageGetHeight + image.y);', 'Image x read after the clip for the center offset.'),
        'image_y': a('float', '        Tmp.v1.add(imageGetWidth + image.x, imageGetHeight + image.y);', 'Image y read after the clip for the center offset.'),
        'scl_thickness': a('float', '        Lines.stroke(Scl.scl(3f), Pal.accent);', 'Scl.scl(3f) callee result passed as stroke thickness with Pal.accent.'),
        'tmp_v1_before_x': a('float', '        Tmp.v1.trns(angle - 90, size);', 'Shared Tmp.v1 x before the call, kept on early throws.'),
        'tmp_v1_before_y': a('float', '        Tmp.v1.trns(angle - 90, size);', 'Shared Tmp.v1 y before the call, kept on early throws.'),
        'tmp_v2_before_x': a('float', '        Tmp.v2.set(Tmp.v1).scl(-1f); //opposite of v1', 'Shared Tmp.v2 x before the call, kept on early throws.'),
        'tmp_v2_before_y': a('float', '        Tmp.v2.set(Tmp.v1).scl(-1f); //opposite of v1', 'Shared Tmp.v2 y before the call, kept on early throws.'),
        'stroke_throws': a('bool', '        Lines.stroke(Scl.scl(3f), Pal.accent);', 'True when Lines.stroke throws; line and reset are skipped.'),
        'line_throws': a('bool', '        Lines.line(Tmp.v1.x, Tmp.v1.y, Tmp.v2.x, Tmp.v2.y);', 'True when Lines.line throws; the reset is skipped.'),
    }
    method_outputs = {
        'image_get_width': a('Variant', '        float imageGetWidth = image.getWidth()/2f;', 'Half image width float32, null when image is null.'),
        'image_get_height': a('Variant', '        float imageGetHeight = image.getHeight()/2f;', 'Half image height float32, null when image is null.'),
        'size': a('Variant', '        float size = Math.max(imageGetWidth, imageGetHeight);', 'Math.max of the half sizes, NaN propagating, null when image is null.'),
        'vsize': a('Variant', '        Vec2 vsize = Scaling.fit.apply(image.getDrawable().getMinWidth(), image.getDrawable().getMinHeight(), imageGetWidth, imageGetHeight);', 'Scaling.fit shared-temp result snapshot, null before the apply.'),
        'tmp_v1': a('Vector2', '        Tmp.v1.add(imageGetWidth + image.x, imageGetHeight + image.y);', 'Final shared Tmp.v1 after trns, clip and center add, or the before value.'),
        'tmp_v2': a('Vector2', '        Tmp.v2.add(imageGetWidth + image.x, imageGetHeight + image.y);', 'Final shared Tmp.v2, negation of clipped v1 plus center, or the before value.'),
        'ops': a('Array', '        Lines.line(Tmp.v1.x, Tmp.v1.y, Tmp.v2.x, Tmp.v2.y);', 'Ordered super draw, scaling fit, trns, clip, stroke, line and reset ops.'),
        'reset_called': a('bool', '        Draw.reset();', 'True only when Draw.reset was reached.'),
        'thrown_error': a('Variant', '        Lines.line(Tmp.v1.x, Tmp.v1.y, Tmp.v2.x, Tmp.v2.y);', 'NullPointerException, StrokeThrow or LineThrow token, else null.'),
        'thrown_stage': a('Variant', '        Lines.line(Tmp.v1.x, Tmp.v1.y, Tmp.v2.x, Tmp.v2.y);', 'image_get_width, drawable_get_min_width, lines_stroke or lines_line.'),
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
        ('N2923', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2923', {})
    source_symbols.upsert_source_slice(GODOT, 'N2923', dict(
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
