"""Liquid.drawPuddle(Puddle) register (N2952, C8-57 SLOT-X4, MIRROR bundle). Ops-descriptor pure-draw frame (precedent MirrorFilter.draw N2923 / Planet.drawClouds N2924, confirmed once at N2948 numbering): ops descriptors, real arc Rand xorshift128+ sequence and table sin in GD. Semantics: f = clamp(amount / (maxLiquid / 1.5)) with maxLiquid 70 (Puddles static import); smag 0.8 on a liquid floor else 0, sscl 25; Draw.color of color shifted HSV value -0.05 (alpha kept, components clamped); main Fill.circle radius f*8 offset by sin(time + contentId*532/53, 25, smag); length f*6, rand.setSeed(content id), three satellites angle draw before length draw, radius f*5, sin offsets by loop index; Draw.color() reset; Drawf.light radius 30f, opacity color.a*f*0.8 only when lightColor.a > 0.001f strict (float32 threshold) and f > 0. Null puddle explodes at the amount read; null tile/floor explodes after f, before any op; a mid throw skips the reset and light. FREE-check at HEAD 4d446f96: java_method exact/prefix/bare 0-hit for Liquid.drawPuddle/CellLiquid.drawPuddle/drawPuddle; characteristic body literals 0-hit in exact_exprs (generic for-loop line owner N2497 and Draw.color() owners incl N1691 deferred, shared decl/amount/f/smag/trns lines claimed once in the merged ledger); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2952 free in ledger/GOAL/registry/git log, ledger 2415 / registry 26020 before slice. MIRROR bundle: bundle java_source contains /type/ (both rows), so after both register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Liquid.java'
PROOF = '/root/C08LiquidDrawPuddleProof'
OWNER = 'SourceContentRegistryRuntimeState.source_liquid_draw_puddle_state'
PREFIX = 'source_liquid_draw_puddle_state'
TESTS = ['test_c08_liquid_draw_puddle_registration', 'test_all_c08_liquid_draw_puddle_input_evidence_is_exact', 'test_liquid_draw_puddle_state', 'test_reference_graph_and_actual_c08_liquid_draw_puddle']
SLICE_SOURCES = ['core/src/mindustry/type/Liquid.java']
EXACT_EXPRS = ['    public void drawPuddle(Puddle puddle){', '        float amount = puddle.amount, x = puddle.x, y = puddle.y;', '        float f = Mathf.clamp(amount / (maxLiquid / 1.5f));', '        float smag = puddle.tile.floor().isLiquid ? 0.8f : 0f, sscl = 25f;', '        Draw.color(Tmp.c1.set(color).shiftValue(-0.05f));', '        Fill.circle(x + Mathf.sin(Time.time + id * 532, sscl, smag), y + Mathf.sin(Time.time + id * 53, sscl, smag), f * 8f);', '        float length = f * 6f;', '        rand.setSeed(id);', '            Tmp.v1.trns(rand.random(360f), rand.random(length));', '            float vx = x + Tmp.v1.x, vy = y + Tmp.v1.y;', '            vx + Mathf.sin(Time.time + i * 532, sscl, smag),', '            vy + Mathf.sin(Time.time + i * 53, sscl, smag),', '        if(lightColor.a > 0.001f && f > 0){', '            Drawf.light(x, y, 30f * f, lightColor, color.a * f * 0.8f);']
JAVA_METHOD = 'Liquid.drawPuddle(Puddle)'
JAVA_CLASS = 'mindustry.type.Liquid'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Liquid.drawPuddle(Puddle) Windows Godot proof -- debt in GOAL.md section 5: the N2952 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (precedent N2923/N2924): ops descriptors with the real arc Rand sequence and table sin computed in GD; owned generic lines not re-claimed: for(int i = 0; i < 3; i++){ (owner N2497), Draw.color() (owners incl N1691) and closing brace lines.', 'Semantics: f = clamp(amount / (70 / 1.5)) float32, NaN amount keeps NaN f (Math.max/min propagate); smag 0.8/0 by floor liquid; shiftValue(-0.05) HSV value leg with clamp, alpha preserved; rand seeded by the CONTENT id, angle before length per satellite; light gate lightColor.a > 0.001f strict in float32 and f > 0; null puddle/tile/floor explosion order pinned; throw_at stages draw_color/fill_circle/loop_circle/draw_color_reset/light record the op then throw, skipping reset/light.', 'Bundled-slice note: the two N2952 methods (Liquid.drawPuddle(Puddle); CellLiquid.drawPuddle(Puddle)) have their own register scripts merging into the SAME N2952 ledger entry; both live in SourceContentRegistryRuntimeState in Java order (Liquid after barColor, CellLiquid after its react); merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/ (both rows), so after both register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 4d446f96: java_method exact/prefix/bare 0-hit for Liquid.drawPuddle/CellLiquid.drawPuddle/drawPuddle; characteristic body literals 0-hit in exact_exprs (generic for-loop line owner N2497 and Draw.color() owners incl N1691 deferred, shared decl/amount/f/smag/trns lines claimed once in the merged ledger); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2952 free in ledger/GOAL/registry/git log, ledger 2415 / registry 26020 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'puddle_null': a('bool', '    public void drawPuddle(Puddle puddle){', 'True when puddle is null; explodes at the amount read.'),
        'amount': a('float', '        float amount = puddle.amount, x = puddle.x, y = puddle.y;', 'Puddle amount feeding f = clamp(amount / (70 / 1.5)).'),
        'x': a('float', '        float amount = puddle.amount, x = puddle.x, y = puddle.y;', 'Puddle x center.'),
        'y': a('float', '        float amount = puddle.amount, x = puddle.x, y = puddle.y;', 'Puddle y center.'),
        'content_id': a('int', '        rand.setSeed(id);', 'Liquid content id: sin phase id*532/id*53 and the rand seed.'),
        'color': a('Color', '        Draw.color(Tmp.c1.set(color).shiftValue(-0.05f));', 'Base liquid color shifted by HSV value -0.05; alpha feeds light opacity.'),
        'light_color': a('Color', '        if(lightColor.a > 0.001f && f > 0){', 'Light color; alpha gate > 0.001f strict.'),
        'tile_null': a('bool', '        float smag = puddle.tile.floor().isLiquid ? 0.8f : 0f, sscl = 25f;', 'True when puddle.tile is null; explodes at floor() after f.'),
        'floor_null': a('bool', '        float smag = puddle.tile.floor().isLiquid ? 0.8f : 0f, sscl = 25f;', 'True when tile.floor() is null; explodes at isLiquid.'),
        'floor_is_liquid': a('bool', '        float smag = puddle.tile.floor().isLiquid ? 0.8f : 0f, sscl = 25f;', 'True gives smag 0.8, false gives 0.'),
        'time': a('float', '        Fill.circle(x + Mathf.sin(Time.time + id * 532, sscl, smag), y + Mathf.sin(Time.time + id * 53, sscl, smag), f * 8f);', 'Time.time for the sin offsets.'),
        'throw_at': a('String', '        Draw.color(Tmp.c1.set(color).shiftValue(-0.05f));', 'Descriptor stage that throws after its op: draw_color/fill_circle/loop_circle/draw_color_reset/light, empty for none.'),
    }
    method_outputs = {
        'ops': a('Array', '        Fill.circle(x + Mathf.sin(Time.time + id * 532, sscl, smag), y + Mathf.sin(Time.time + id * 53, sscl, smag), f * 8f);', 'draw_color, main fill_circle, three loop fill_circles, draw_color_reset, optional light, in Java order.'),
        'f': a('Variant', '        float f = Mathf.clamp(amount / (maxLiquid / 1.5f));', 'Clamped fill fraction; null only when the puddle itself is null.'),
        'smag': a('Variant', '        float smag = puddle.tile.floor().isLiquid ? 0.8f : 0f, sscl = 25f;', '0.8 on a liquid floor else 0; null when thrown before the floor read.'),
        'light_drawn': a('bool', '            Drawf.light(x, y, 30f * f, lightColor, color.a * f * 0.8f);', 'True only when the light gate passed and the light op ran.'),
        'thrown_error': a('Variant', '    public void drawPuddle(Puddle puddle){', 'NullPointerException or stage throw token, else null.'),
        'thrown_stage': a('Variant', '    public void drawPuddle(Puddle puddle){', 'puddle_amount/tile_floor/floor_is_liquid or the throw_at stage, else null.'),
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
        ('N2952', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2952', {})
    source_symbols.upsert_source_slice(GODOT, 'N2952', dict(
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
