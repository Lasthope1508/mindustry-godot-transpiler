"""CellLiquid.drawPuddle(Puddle) register (N2952, C8-57 SLOT-X4, MIRROR bundle). Ops-descriptor pure-draw frame (precedent N2923/N2924); super.drawPuddle is the Liquid leg callee-result (its ops lead, its throw cuts this body, so a null tile explodes in super at tile_floor and the baseLayer precedence leg never sees a null tile -- draft trap corrected). Semantics: baseLayer Layer.blockOver 35 when block solid or build present else Layer.debris 20 - 0.5 = 19.5, null block explodes at the solid read; local id is the puddle id shadowing the content id; f/smag recomputed as in super; length max(f, 0.3) * 9; rand.setSeed(puddle id); per cell Draw.z(baseLayer + i/1000f float division + (id % 100)/10000f Java remainder sign), trns angle/length draws, Draw.color(colorFrom, colorTo, rand(1)) lerp, Fill.circle radius f*3.8*rand(0.35,1)*absin(time + ((i+id)%60)*54, 75*rand(1,2), 1) with the radius draw before the absin scale draw; Draw.color() reset at the end, Draw.z never reset; cells <= 0 skips the loop, reset still runs. FREE-check at HEAD 4d446f96: java_method exact/prefix/bare 0-hit for Liquid.drawPuddle/CellLiquid.drawPuddle/drawPuddle; characteristic body literals 0-hit in exact_exprs (generic for-loop line owner N2497 and Draw.color() owners incl N1691 deferred, shared decl/amount/f/smag/trns lines claimed once in the merged ledger); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2952 free in ledger/GOAL/registry/git log, ledger 2415 / registry 26020 before slice. MIRROR bundle: bundle java_source contains /type/ (both rows), so after both register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/CellLiquid.java'
PROOF = '/root/C08CellLiquidDrawPuddleProof'
OWNER = 'SourceContentRegistryRuntimeState.source_cell_liquid_draw_puddle_state'
PREFIX = 'source_cell_liquid_draw_puddle_state'
TESTS = ['test_c08_cell_liquid_draw_puddle_registration', 'test_all_c08_cell_liquid_draw_puddle_input_evidence_is_exact', 'test_cell_liquid_draw_puddle_state', 'test_reference_graph_and_actual_c08_cell_liquid_draw_puddle']
SLICE_SOURCES = ['core/src/mindustry/type/CellLiquid.java']
EXACT_EXPRS = ['    public void drawPuddle(Puddle puddle){', '        super.drawPuddle(puddle);', '        float baseLayer = puddle.tile != null && puddle.tile.block().solid || puddle.tile.build != null ? Layer.blockOver : Layer.debris - 0.5f;', '        int id = puddle.id;', '        float length = Math.max(f, 0.3f) * 9f;', '        for(int i = 0; i < cells; i++){', '            Draw.z(baseLayer + i/1000f + (id % 100) / 10000f);', '            Draw.color(colorFrom, colorTo, rand.random(1f));', '            f * 3.8f * rand.random(0.35f, 1f) * Mathf.absin(Time.time + ((i + id) % 60) * 54, 75f * rand.random(1f, 2f), 1f));']
JAVA_METHOD = 'CellLiquid.drawPuddle(Puddle)'
JAVA_CLASS = 'mindustry.type.CellLiquid'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['CellLiquid.drawPuddle(Puddle) Windows Godot proof -- debt in GOAL.md section 5: the N2952 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (precedent N2923/N2924); super leg is callee-result of Liquid.drawPuddle; owned generic/shared lines not re-claimed: Draw.color() (owners incl N1691), the shared decl/amount/f/smag/trns/vx/sin lines claimed by the Liquid leg of this same slice, and closing brace lines.', 'Semantics: super first (null tile/puddle explodes there, baseLayer precedence leg unreachable for null tile -- draft deviation recorded); baseLayer 35 vs 19.5; puddle id seeds rand and feeds (id % 100) and ((i + id) % 60) with Java remainder sign; i/1000f is float division (draft int-division claim corrected); per-cell draw order z, angle, length, color mix, radius rand, absin scale rand; no Draw.z reset asymmetry; cells <= 0 loop skipped, final reset unconditional.', 'Bundled-slice note: the two N2952 methods (Liquid.drawPuddle(Puddle); CellLiquid.drawPuddle(Puddle)) have their own register scripts merging into the SAME N2952 ledger entry; both live in SourceContentRegistryRuntimeState in Java order (Liquid after barColor, CellLiquid after its react); merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/ (both rows), so after both register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 4d446f96: java_method exact/prefix/bare 0-hit for Liquid.drawPuddle/CellLiquid.drawPuddle/drawPuddle; characteristic body literals 0-hit in exact_exprs (generic for-loop line owner N2497 and Draw.color() owners incl N1691 deferred, shared decl/amount/f/smag/trns lines claimed once in the merged ledger); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2952 free in ledger/GOAL/registry/git log, ledger 2415 / registry 26020 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'puddle_null': a('bool', '        super.drawPuddle(puddle);', 'True when puddle is null; explodes inside super.'),
        'amount': a('float', '        super.drawPuddle(puddle);', 'Puddle amount, read by super and recomputed here for f.'),
        'x': a('float', '        super.drawPuddle(puddle);', 'Puddle x center.'),
        'y': a('float', '        super.drawPuddle(puddle);', 'Puddle y center.'),
        'puddle_id': a('int', '        int id = puddle.id;', 'Puddle id: rand seed, (id % 100) z offset, ((i + id) % 60) absin phase.'),
        'content_id': a('int', '        super.drawPuddle(puddle);', 'Liquid content id forwarded to the super leg seed/sin phase.'),
        'color': a('Color', '        super.drawPuddle(puddle);', 'Base liquid color forwarded to super.'),
        'light_color': a('Color', '        super.drawPuddle(puddle);', 'Light color forwarded to super.'),
        'tile_null': a('bool', '        float baseLayer = puddle.tile != null && puddle.tile.block().solid || puddle.tile.build != null ? Layer.blockOver : Layer.debris - 0.5f;', 'True when puddle.tile is null; super explodes first at tile_floor.'),
        'floor_null': a('bool', '        super.drawPuddle(puddle);', 'True when tile.floor() is null; explodes inside super.'),
        'floor_is_liquid': a('bool', '        super.drawPuddle(puddle);', 'True gives smag 0.8 in both legs.'),
        'block_null': a('bool', '        float baseLayer = puddle.tile != null && puddle.tile.block().solid || puddle.tile.build != null ? Layer.blockOver : Layer.debris - 0.5f;', 'True when tile.block() is null; explodes at the solid read.'),
        'block_solid': a('bool', '        float baseLayer = puddle.tile != null && puddle.tile.block().solid || puddle.tile.build != null ? Layer.blockOver : Layer.debris - 0.5f;', 'True selects Layer.blockOver 35.'),
        'build_present': a('bool', '        float baseLayer = puddle.tile != null && puddle.tile.block().solid || puddle.tile.build != null ? Layer.blockOver : Layer.debris - 0.5f;', 'True selects Layer.blockOver 35 even when not solid.'),
        'cells': a('int', '        for(int i = 0; i < cells; i++){', 'Cell loop count, 6 default; <= 0 skips the loop.'),
        'color_from': a('Color', '            Draw.color(colorFrom, colorTo, rand.random(1f));', 'Lerp start color per cell.'),
        'color_to': a('Color', '            Draw.color(colorFrom, colorTo, rand.random(1f));', 'Lerp end color per cell.'),
        'time': a('float', '            f * 3.8f * rand.random(0.35f, 1f) * Mathf.absin(Time.time + ((i + id) % 60) * 54, 75f * rand.random(1f, 2f), 1f));', 'Time.time for sin/absin phases.'),
        'throw_at': a('String', '        super.drawPuddle(puddle);', 'Descriptor stage that throws after its op; super stages plus draw_z/cell_draw_color/cell_fill_circle/cell_draw_color_reset.'),
    }
    method_outputs = {
        'ops': a('Array', '            Draw.z(baseLayer + i/1000f + (id % 100) / 10000f);', 'Super ops, then per cell draw_z/draw_color/fill_circle, final draw_color_reset.'),
        'base_layer': a('Variant', '        float baseLayer = puddle.tile != null && puddle.tile.block().solid || puddle.tile.build != null ? Layer.blockOver : Layer.debris - 0.5f;', '35.0 blockOver or 19.5 debris-0.5; null when super or the block read threw.'),
        'f': a('Variant', '        float length = Math.max(f, 0.3f) * 9f;', 'Clamped fill fraction recomputed after super.'),
        'smag': a('Variant', '        super.drawPuddle(puddle);', '0.8 on a liquid floor else 0.'),
        'thrown_error': a('Variant', '        super.drawPuddle(puddle);', 'NullPointerException or stage throw token, else null.'),
        'thrown_stage': a('Variant', '        super.drawPuddle(puddle);', 'Super stage, block_solid, or the throw_at stage, else null.'),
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
