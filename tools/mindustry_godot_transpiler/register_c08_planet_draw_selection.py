"""Planet.drawSelection(VertexBatch3D,Sector,Color,float,float) register (N2954, C8-58 SLOT-X2, MIRROR bundle). Ops-descriptor pure-draw frame (precedent N2923/N2924): quad ops descriptors, real in-place scl/setLength mutation in GD. Semantics: arad = (outlineRad + length) * radius float32 before sector read; per corner next/curr/tile vectors scl(arad) in place, inner points setLength(dst - stroke) from tile, quad(curr, next, innerNext, innerCurr, color), restore tile/next/curr by scl(1/arad). Quad throw or null batch leaves vectors scaled; arad 0 restores through infinity into NaN; stroke past dst gives negative setLength keeping direction at absolute length; single corner scales/restores twice through the same index. FREE-check at HEAD 229e81e4: java_method exact/prefix/bare 0-hit for Planet.drawBorders/Planet.drawSelection/drawBorders/drawSelection; characteristic body literals 0-hit in exact_exprs (for-loop and corner-decl lines owner N2827 deferred, closing braces generic); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2954 free in ledger/GOAL/registry/git log, ledger 2417 / registry 26103 before slice. MIRROR bundle: bundle java_source contains /type/ (both rows, same Planet.java), so after both register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Planet.java'
PROOF = '/root/C08PlanetDrawSelectionProof'
OWNER = 'SourceContentRegistryRuntimeState.source_planet_draw_selection_state'
PREFIX = 'source_planet_draw_selection_state'
TESTS = ['test_c08_planet_draw_selection_registration', 'test_all_c08_planet_draw_selection_input_evidence_is_exact', 'test_planet_draw_selection_state', 'test_reference_graph_and_actual_c08_planet_draw_selection']
SLICE_SOURCES = ['core/src/mindustry/type/Planet.java']
EXACT_EXPRS = ['    public void drawSelection(VertexBatch3D batch, Sector sector, Color color, float stroke, float length){', '        float arad = (outlineRad + length) * radius;', '            Corner next = sector.tile.corners[(i + 1) % sector.tile.corners.length];', '            Corner curr = sector.tile.corners[i];', '            next.v.scl(arad);', '            curr.v.scl(arad);', '            sector.tile.v.scl(arad);', '            Tmp.v31.set(curr.v).sub(sector.tile.v).setLength(curr.v.dst(sector.tile.v) - stroke).add(sector.tile.v);', '            Tmp.v32.set(next.v).sub(sector.tile.v).setLength(next.v.dst(sector.tile.v) - stroke).add(sector.tile.v);', '            batch.quad(curr.v, next.v, Tmp.v32, Tmp.v31, color);', '            sector.tile.v.scl(1f / arad);', '            next.v.scl(1f / arad);', '            curr.v.scl(1f /arad);']
JAVA_METHOD = 'Planet.drawSelection(VertexBatch3D,Sector,Color,float,float)'
JAVA_CLASS = 'mindustry.type.Planet'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Planet.drawSelection(VertexBatch3D,Sector,Color,float,float) Windows Godot proof -- debt in GOAL.md section 5: the N2954 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (precedent N2923/N2924): quad ops descriptors with real in-place mutation in GD; owned generic lines not re-claimed: for-loop line (owner N2827, Planet.fill) and closing brace lines.', 'Semantics: arad before sector; scale order next/curr/tile, restore order tile/next/curr; quad throw/batch null keeps scaled vectors; arad 0 NaN restore bug-faithful; negative setLength absolute-length direction; corners modeled by index (single corner double scale/restore).', 'Bundled-slice note: the two N2954 methods (Planet.drawBorders(VertexBatch3D,Sector,Color,float); Planet.drawSelection(VertexBatch3D,Sector,Color,float,float)) have their own register scripts merging into the SAME N2954 ledger entry; both live in SourceContentRegistryRuntimeState in Java order (drawBorders after drawClouds, drawSelection after fill); merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/ (both rows, same Planet.java), so after both register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 229e81e4: java_method exact/prefix/bare 0-hit for Planet.drawBorders/Planet.drawSelection/drawBorders/drawSelection; characteristic body literals 0-hit in exact_exprs (for-loop and corner-decl lines owner N2827 deferred, closing braces generic); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2954 free in ledger/GOAL/registry/git log, ledger 2417 / registry 26103 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'batch_null': a('bool', '    public void drawSelection(VertexBatch3D batch, Sector sector, Color color, float stroke, float length){', 'True when batch is null; explodes at first quad, vectors stay scaled.'),
        'sector_null': a('bool', '        for(int i = 0; i < sector.tile.corners.length; i++){', 'True when sector is null; explodes after arad.'),
        'tile_null': a('bool', '        for(int i = 0; i < sector.tile.corners.length; i++){', 'True when sector.tile is null; same stage as sector null.'),
        'corners_null': a('bool', '        for(int i = 0; i < sector.tile.corners.length; i++){', 'True when corners array is null; explodes at length.'),
        'corners': a('Array', '            Corner curr = sector.tile.corners[i];', 'Corner vectors mutated in place per index, null element for null corner/v.'),
        'tile_v': a('Variant', '            sector.tile.v.scl(arad);', 'Tile vector scaled/restored in place, null explodes at tile scl after corners scaled.'),
        'color': a('Variant', '            batch.quad(curr.v, next.v, Tmp.v32, Tmp.v31, color);', 'Quad color forwarded verbatim, null included.'),
        'stroke': a('float', '            Tmp.v31.set(curr.v).sub(sector.tile.v).setLength(curr.v.dst(sector.tile.v) - stroke).add(sector.tile.v);', 'Inner point inset: setLength(dst - stroke).'),
        'length': a('float', '        float arad = (outlineRad + length) * radius;', 'Extra length in arad = (outlineRad + length) * radius.'),
        'outline_rad': a('float', '        float arad = (outlineRad + length) * radius;', 'Outline radius factor.'),
        'radius': a('float', '        float arad = (outlineRad + length) * radius;', 'Planet radius.'),
        'prior_tmp31': a('Vector3', '            Tmp.v31.set(curr.v).sub(sector.tile.v).setLength(curr.v.dst(sector.tile.v) - stroke).add(sector.tile.v);', 'Prior Tmp.v31 kept until first write.'),
        'prior_tmp32': a('Vector3', '            Tmp.v32.set(next.v).sub(sector.tile.v).setLength(next.v.dst(sector.tile.v) - stroke).add(sector.tile.v);', 'Prior Tmp.v32 kept until first write.'),
        'throw_at': a('String', '            batch.quad(curr.v, next.v, Tmp.v32, Tmp.v31, color);', 'Descriptor stage quad throws after its op at throw_call, empty for none.'),
        'throw_call': a('int', '            batch.quad(curr.v, next.v, Tmp.v32, Tmp.v31, color);', 'Zero-based quad call index that throws, -1 for none.'),
    }
    method_outputs = {
        'ops': a('Array', '            batch.quad(curr.v, next.v, Tmp.v32, Tmp.v31, color);', 'One quad op per corner: curr, next, inner next, inner curr, color.'),
        'arad': a('float', '        float arad = (outlineRad + length) * radius;', '(outlineRad + length) * radius float32, computed before sector read.'),
        'corners_after': a('Array', '            curr.v.scl(arad);', 'Corner vectors final: restored, scaled on throw, NaN when arad 0.'),
        'tile_v_after': a('Variant', '            sector.tile.v.scl(1f / arad);', 'Tile vector final, restored first on success.'),
        'tmp31': a('Vector3', '            Tmp.v31.set(curr.v).sub(sector.tile.v).setLength(curr.v.dst(sector.tile.v) - stroke).add(sector.tile.v);', 'Final inner curr point.'),
        'tmp32': a('Vector3', '            Tmp.v32.set(next.v).sub(sector.tile.v).setLength(next.v.dst(sector.tile.v) - stroke).add(sector.tile.v);', 'Final inner next point.'),
        'thrown_error': a('Variant', '    public void drawSelection(VertexBatch3D batch, Sector sector, Color color, float stroke, float length){', 'NullPointerException or QuadThrow, else null.'),
        'thrown_stage': a('Variant', '    public void drawSelection(VertexBatch3D batch, Sector sector, Color color, float stroke, float length){', 'sector_tile/corners_length/next_scl/curr_scl/tile_scl/batch_quad/quad, else null.'),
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
        ('N2954', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2954', {})
    source_symbols.upsert_source_slice(GODOT, 'N2954', dict(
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
