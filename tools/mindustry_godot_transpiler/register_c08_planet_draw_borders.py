"""Planet.drawBorders(VertexBatch3D,Sector,Color,float) register (N2954, C8-58 SLOT-X2, MIRROR bundle). Ops-descriptor pure-draw frame (precedent MirrorFilter.draw N2923 / Planet.drawClouds N2924): tri2 ops descriptors, real arc absin table sin and Vec3 setLength in GD. Semantics: Tmp.c1.set(base).a((base.a + 0.3 + absin(globalTime, 5, 0.3)) * alpha) unclamped; r1 = radius, r2 = outlineRad * radius + 0.001 float32; per corner wrap next, tri2(v31=c@r2, v32=next@r2, v33=c@r1) then tri2(v31=next@r2, v32=next@r1, v33=c@r1). Null base explodes at color set before sector, prior Tmp color kept; null sector/tile after color+radii; null corner leaves tmp partial; null batch at first tri2 with tmp computed; empty corners no-op even null batch. FREE-check at HEAD 229e81e4: java_method exact/prefix/bare 0-hit for Planet.drawBorders/Planet.drawSelection/drawBorders/drawSelection; characteristic body literals 0-hit in exact_exprs (for-loop and corner-decl lines owner N2827 deferred, closing braces generic); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2954 free in ledger/GOAL/registry/git log, ledger 2417 / registry 26103 before slice. MIRROR bundle: bundle java_source contains /type/ (both rows, same Planet.java), so after both register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Planet.java'
PROOF = '/root/C08PlanetDrawBordersProof'
OWNER = 'SourceContentRegistryRuntimeState.source_planet_draw_borders_state'
PREFIX = 'source_planet_draw_borders_state'
TESTS = ['test_c08_planet_draw_borders_registration', 'test_all_c08_planet_draw_borders_input_evidence_is_exact', 'test_planet_draw_borders_state', 'test_reference_graph_and_actual_c08_planet_draw_borders']
SLICE_SOURCES = ['core/src/mindustry/type/Planet.java']
EXACT_EXPRS = ['    public void drawBorders(VertexBatch3D batch, Sector sector, Color base, float alpha){', '        Color color = Tmp.c1.set(base).a((base.a + 0.3f + Mathf.absin(Time.globalTime, 5f, 0.3f)) * alpha);', '        float r1 = radius;', '        float r2 = outlineRad * radius + 0.001f;', '            Tmp.v31.set(c.v).setLength(r2);', '            Tmp.v32.set(next.v).setLength(r2);', '            Tmp.v33.set(c.v).setLength(r1);', '            batch.tri2(Tmp.v31, Tmp.v32, Tmp.v33, color);', '            Tmp.v31.set(next.v).setLength(r2);', '            Tmp.v32.set(next.v).setLength(r1);', '            Tmp.v33.set(c.v).setLength(r1);']
JAVA_METHOD = 'Planet.drawBorders(VertexBatch3D,Sector,Color,float)'
JAVA_CLASS = 'mindustry.type.Planet'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Planet.drawBorders(VertexBatch3D,Sector,Color,float) Windows Godot proof -- debt in GOAL.md section 5: the N2954 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (precedent N2923/N2924): tri2 ops descriptors with real absin/setLength in GD; owned generic lines not re-claimed: for-loop and corner-decl lines (owner N2827, Planet.fill) and closing brace lines.', 'Semantics: color alpha (base.a + 0.3 + absin(globalTime,5,0.3)) * alpha unclamped float32 stepwise; r2 outlineRad*radius+0.001; wrap (i+1)%length; two tri2 per corner fixed vertex order, Tmp.v31/v32/v33 overwritten per tri and pinned final/partial; base null before sector, sector/tile null after color, corner/next null partial tmp, batch null at first tri2, tri2 throw keeps recorded ops.', 'Bundled-slice note: the two N2954 methods (Planet.drawBorders(VertexBatch3D,Sector,Color,float); Planet.drawSelection(VertexBatch3D,Sector,Color,float,float)) have their own register scripts merging into the SAME N2954 ledger entry; both live in SourceContentRegistryRuntimeState in Java order (drawBorders after drawClouds, drawSelection after fill); merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/ (both rows, same Planet.java), so after both register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD 229e81e4: java_method exact/prefix/bare 0-hit for Planet.drawBorders/Planet.drawSelection/drawBorders/drawSelection; characteristic body literals 0-hit in exact_exprs (for-loop and corner-decl lines owner N2827 deferred, closing braces generic); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2954 free in ledger/GOAL/registry/git log, ledger 2417 / registry 26103 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'batch_null': a('bool', '    public void drawBorders(VertexBatch3D batch, Sector sector, Color base, float alpha){', 'True when batch is null; explodes at the first tri2 after tmp vectors computed.'),
        'sector_null': a('bool', '        for(int i = 0; i < sector.tile.corners.length; i++){', 'True when sector is null; explodes after color and radii.'),
        'tile_null': a('bool', '        for(int i = 0; i < sector.tile.corners.length; i++){', 'True when sector.tile is null; same stage as sector null.'),
        'corners_null': a('bool', '        for(int i = 0; i < sector.tile.corners.length; i++){', 'True when corners array is null; explodes at length.'),
        'corners': a('Array', '            Corner c = sector.tile.corners[i], next = sector.tile.corners[(i+1) % sector.tile.corners.length];', 'Corner vectors in order, null element for a null corner; wrap to next.'),
        'base_null': a('bool', '        Color color = Tmp.c1.set(base).a((base.a + 0.3f + Mathf.absin(Time.globalTime, 5f, 0.3f)) * alpha);', 'True when base is null; explodes at Tmp.c1.set before sector read.'),
        'base': a('Color', '        Color color = Tmp.c1.set(base).a((base.a + 0.3f + Mathf.absin(Time.globalTime, 5f, 0.3f)) * alpha);', 'Base color copied into Tmp.c1, alpha replaced unclamped.'),
        'alpha': a('float', '        Color color = Tmp.c1.set(base).a((base.a + 0.3f + Mathf.absin(Time.globalTime, 5f, 0.3f)) * alpha);', 'Alpha multiplier, unclamped.'),
        'global_time': a('float', '        Color color = Tmp.c1.set(base).a((base.a + 0.3f + Mathf.absin(Time.globalTime, 5f, 0.3f)) * alpha);', 'Time.globalTime for absin(globalTime, 5, 0.3).'),
        'radius': a('float', '        float r1 = radius;', 'Planet radius, r1.'),
        'outline_rad': a('float', '        float r2 = outlineRad * radius + 0.001f;', 'Outline radius factor for r2.'),
        'prior_color': a('Color', '        Color color = Tmp.c1.set(base).a((base.a + 0.3f + Mathf.absin(Time.globalTime, 5f, 0.3f)) * alpha);', 'Prior Tmp.c1 kept when base is null.'),
        'prior_tmp31': a('Vector3', '            Tmp.v31.set(c.v).setLength(r2);', 'Prior Tmp.v31 kept until first write.'),
        'prior_tmp32': a('Vector3', '            Tmp.v32.set(next.v).setLength(r2);', 'Prior Tmp.v32 kept until first write.'),
        'prior_tmp33': a('Vector3', '            Tmp.v33.set(c.v).setLength(r1);', 'Prior Tmp.v33 kept until first write.'),
        'throw_at': a('String', '            batch.tri2(Tmp.v31, Tmp.v32, Tmp.v33, color);', 'Descriptor stage tri2 throws after its op at throw_call, empty for none.'),
        'throw_call': a('int', '            batch.tri2(Tmp.v31, Tmp.v32, Tmp.v33, color);', 'Zero-based tri2 call index that throws, -1 for none.'),
    }
    method_outputs = {
        'ops': a('Array', '            batch.tri2(Tmp.v31, Tmp.v32, Tmp.v33, color);', 'Two tri2 ops per corner in Java vertex order with the computed color.'),
        'color': a('Color', '        Color color = Tmp.c1.set(base).a((base.a + 0.3f + Mathf.absin(Time.globalTime, 5f, 0.3f)) * alpha);', 'Tmp.c1 final: computed color, or prior when base null.'),
        'r1': a('Variant', '        float r1 = radius;', 'Radius; null when base null threw first.'),
        'r2': a('Variant', '        float r2 = outlineRad * radius + 0.001f;', 'outlineRad * radius + 0.001 float32; null when base null.'),
        'tmp31': a('Vector3', '            Tmp.v31.set(next.v).setLength(r2);', 'Final Tmp.v31, partial on explosion.'),
        'tmp32': a('Vector3', '            Tmp.v32.set(next.v).setLength(r1);', 'Final Tmp.v32, partial on explosion.'),
        'tmp33': a('Vector3', '            Tmp.v33.set(c.v).setLength(r1);', 'Final Tmp.v33, partial on explosion.'),
        'thrown_error': a('Variant', '    public void drawBorders(VertexBatch3D batch, Sector sector, Color base, float alpha){', 'NullPointerException or Tri2Throw, else null.'),
        'thrown_stage': a('Variant', '    public void drawBorders(VertexBatch3D batch, Sector sector, Color base, float alpha){', 'color_set/sector_tile/corners_length/corner_v/next_v/batch_tri2/tri2, else null.'),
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
