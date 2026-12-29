"""Planet.drawArcLine(VertexBatch3D,Vec3,Vec3,Color,Color,float,float,int,float) register (N2958, C8-59 SLOT-X1, MIRROR bundle). Ops-descriptor pure-draw frame (precedent MirrorFilter.draw N2923 / Planet.drawClouds N2924): shared drawArc preamble (exact lines claimed on the drawArc leg, deferred here), tmpNormal = nor((point1 - point2) cross (point2 - point3)) from the filled points, per sample color set twice around two Bezier vertices offset plus/minus normal * stroke (valueAt recomputed per vertex), then Gl.disable(Gl.cullFace) after the loop, flush Gl.triangleStrip, Gl.enable(Gl.cullFace); flush throw leaves cullFace disabled, null batch with negative pointCount still disables cullFace before exploding at flush. FREE-check at HEAD ad2cd736: java_method exact/prefix/bare 0-hit for Planet.drawArc/Planet.drawArcLine/drawArc/drawArcLine; characteristic body literals 0-hit in exact_exprs except scaledOutlineRad line owner N2827 and closing braces generic (points.clear() is 0-hit, claimed on the drawArc leg; shared preamble lines claimed once on drawArc, deferred on drawArcLine); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2958 free in ledger/GOAL/registry, ledger 2421 / registry 26413 before slice. MIRROR bundle: bundle java_source contains /type/ (both rows, same Planet.java), so after both register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Planet.java'
PROOF = '/root/C08PlanetDrawArcLineProof'
OWNER = 'SourceContentRegistryRuntimeState.source_planet_draw_arc_line_state'
PREFIX = 'source_planet_draw_arc_line_state'
TESTS = ['test_c08_planet_draw_arc_line_registration', 'test_all_c08_planet_draw_arc_line_input_evidence_is_exact', 'test_planet_draw_arc_line_state', 'test_reference_graph_and_actual_c08_planet_draw_arc_line']
SLICE_SOURCES = ['core/src/mindustry/type/Planet.java']
EXACT_EXPRS = ['    public void drawArcLine(VertexBatch3D batch, Vec3 a, Vec3 b, Color from, Color to, float length, float timeScale, int pointCount, float stroke){', '        Vec3 normal = tmpNormal;', '        Vec3 point1 = points.get(0), point2 = points.get(1), point3 = points.get(2);', '        normal.set(point1).sub(point2).crs(point2.x - point3.x, point2.y - point3.y, point2.z - point3.z).nor();', '            batch.vertex(Tmp.bz3.valueAt(Tmp.v32, f).add(normal, stroke));', '            batch.vertex(Tmp.bz3.valueAt(Tmp.v32, f).add(normal, -stroke));', '        Gl.disable(Gl.cullFace);', '        batch.flush(Gl.triangleStrip);', '        Gl.enable(Gl.cullFace);']
JAVA_METHOD = 'Planet.drawArcLine(VertexBatch3D,Vec3,Vec3,Color,Color,float,float,int,float)'
JAVA_CLASS = 'mindustry.type.Planet'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Planet.drawArcLine(VertexBatch3D,Vec3,Vec3,Color,Color,float,float,int,float) Windows Godot proof -- debt in GOAL.md section 5: the N2958 proof runs headless on Linux here and waits for a Windows Godot run.', 'Ops-descriptor pure-draw frame (precedent N2923/N2924): color/vertex/gl ops descriptors with real cross/nor/Bezier in GD; owned generic lines not re-claimed: scaledOutlineRad line (owner N2827), shared preamble and loop lines (owner N2958 drawArc leg), closing brace lines.', 'Semantics: normal from points[0..2] cross product normalized (zero cross stays zero); vertex pair valueAt recomputed, add(normal, stroke) then add(normal, -stroke), color set before each vertex; Gl.disable after loop, flush throw cullFace stuck disabled, gl_enable last; batch null in loop explodes before any Gl op, batch null with no samples disables cullFace then explodes at flush.', 'Bundled-slice note: the two N2958 methods (Planet.drawArc(VertexBatch3D,Vec3,Vec3,Color,Color,float,float,int); Planet.drawArcLine(VertexBatch3D,Vec3,Vec3,Color,Color,float,float,int,float)) have their own register scripts merging into the SAME N2958 ledger entry; both live in SourceContentRegistryRuntimeState in Java order (after renderSectors, before lookAt); merge idempotent and order preserving.', "MIRROR bundle: bundle java_source contains /type/ (both rows, same Planet.java), so after both register scripts run, the merged contract keyed by the '; '-joined godot_owner of ALL bundle owners (N2701 rule) is created manually via upsert_source_api_contract with canonical_contract='source_api_contracts.<joined owner>', then the type_slices shard and type_api_contracts shard are rebuilt (slices before contracts) and verified at JSON level.", 'FREE-check at HEAD ad2cd736: java_method exact/prefix/bare 0-hit for Planet.drawArc/Planet.drawArcLine/drawArc/drawArcLine; characteristic body literals 0-hit in exact_exprs except scaledOutlineRad line owner N2827 and closing braces generic (points.clear() is 0-hit, claimed on the drawArc leg; shared preamble lines claimed once on drawArc, deferred on drawArcLine); registry stems and GD symbols 0-hit; planned register/test/proof files absent; N2958 free in ledger/GOAL/registry, ledger 2421 / registry 26413 before slice.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'batch_null': a('bool', '    public void drawArcLine(VertexBatch3D batch, Vec3 a, Vec3 b, Color from, Color to, float length, float timeScale, int pointCount, float stroke){', 'True when batch is null; explodes at first batch.color after color computed, or at flush when no samples.'),
        'a_null': a('bool', '        float dot = 1f - (Tmp.v32.set(a).nor().dot(Tmp.v33.set(b).nor()) + 1f)/2f;', 'True when a is null; explodes at Tmp.v32.set(a) before b read.'),
        'a': a('Vector3', '        float dot = 1f - (Tmp.v32.set(a).nor().dot(Tmp.v33.set(b).nor()) + 1f)/2f;', 'Arc start point; normalized into Tmp.v32 for dot, rescaled into points[2].'),
        'b_null': a('bool', '        float dot = 1f - (Tmp.v32.set(a).nor().dot(Tmp.v33.set(b).nor()) + 1f)/2f;', 'True when b is null; explodes at Tmp.v33.set(b) after Tmp.v32 written.'),
        'b': a('Vector3', '        float dot = 1f - (Tmp.v32.set(a).nor().dot(Tmp.v33.set(b).nor()) + 1f)/2f;', 'Arc end point; normalized for dot, avg source, rescaled into points[0].'),
        'from_null': a('bool', '            Tmp.c1.set(from).lerp(to, (f + Time.globalTime / timeScale) % 1f);', 'True when from is null; explodes at Tmp.c1.set(from) after points mutated.'),
        'from': a('Color', '            Tmp.c1.set(from).lerp(to, (f + Time.globalTime / timeScale) % 1f);', 'Gradient start color copied into Tmp.c1 each sample.'),
        'to_null': a('bool', '            Tmp.c1.set(from).lerp(to, (f + Time.globalTime / timeScale) % 1f);', 'True when to is null; explodes in lerp after Tmp.c1 set to from.'),
        'to': a('Color', '            Tmp.c1.set(from).lerp(to, (f + Time.globalTime / timeScale) % 1f);', 'Gradient end color; arc lerp clamps each component.'),
        'length': a('float', '        avg.setLength(radius * (1f + length) + dot * 1.35f);', 'Arc height factor in avg setLength radius * (1 + length) + dot * 1.35.'),
        'time_scale': a('float', '            Tmp.c1.set(from).lerp(to, (f + Time.globalTime / timeScale) % 1f);', 'Divisor for globalTime in the gradient phase.'),
        'point_count': a('int', '        for(int i = 0; i < pointCount + 1; i++){', 'Samples minus one; loop runs pointCount + 1 times, zero gives NaN f.'),
        'global_time': a('float', '            Tmp.c1.set(from).lerp(to, (f + Time.globalTime / timeScale) % 1f);', 'Time.globalTime gradient phase offset.'),
        'radius': a('float', '        avg.setLength(radius * (1f + length) + dot * 1.35f);', 'Planet radius.'),
        'outline_rad': a('float', '        float scaledOutlineRad = outlineRad * radius;', 'Outline radius factor for scaledOutlineRad.'),
        'prior_color': a('Color', '            Tmp.c1.set(from).lerp(to, (f + Time.globalTime / timeScale) % 1f);', 'Prior Tmp.c1 kept when from is null or no samples run.'),
        'prior_tmp31': a('Vector3', '        Vec3 avg = Tmp.v31.set(b).add(a).scl(0.5f);', 'Prior Tmp.v31 kept until avg written.'),
        'prior_tmp32': a('Vector3', '        float dot = 1f - (Tmp.v32.set(a).nor().dot(Tmp.v33.set(b).nor()) + 1f)/2f;', 'Prior Tmp.v32 kept when a is null.'),
        'prior_tmp33': a('Vector3', '        points.addAll(Tmp.v33.set(b).setLength(scaledOutlineRad), Tmp.v31, Tmp.v34.set(a).setLength(scaledOutlineRad));', 'Prior Tmp.v33 kept until points filled.'),
        'prior_tmp34': a('Vector3', '        points.addAll(Tmp.v33.set(b).setLength(scaledOutlineRad), Tmp.v31, Tmp.v34.set(a).setLength(scaledOutlineRad));', 'Prior Tmp.v34 kept until points filled.'),
        'prior_points': a('Array', '        points.clear();', 'Prior shared points seq kept when a or b is null.'),
        'throw_at': a('String', '            batch.color(Tmp.c1);', 'Descriptor stage that throws after its op: color/vertex/flush (line also gl_disable/gl_enable), empty for none.'),
        'throw_call': a('int', '            batch.vertex(Tmp.bz3.valueAt(Tmp.v32, f));', 'Zero-based color/vertex call index that throws, -1 for none.'),
        'stroke': a('float', '            batch.vertex(Tmp.bz3.valueAt(Tmp.v32, f).add(normal, stroke));', 'Half-thickness offset along normal for the vertex pair.'),
        'prior_normal': a('Vector3', '        Vec3 normal = tmpNormal;', 'Prior tmpNormal kept when preamble explodes.'),
        'prior_cull_face_enabled': a('bool', '        Gl.disable(Gl.cullFace);', 'Prior Gl cullFace state kept until disable runs.'),
    }
    method_outputs = {
        'ops': a('Array', '            batch.vertex(Tmp.bz3.valueAt(Tmp.v32, f).add(normal, stroke));', 'Color/vertex ops per sample in Java order, then flush (line wraps flush in gl_disable/gl_enable).'),
        'scaled_outline_rad': a('float', '        float scaledOutlineRad = outlineRad * radius;', 'outlineRad * radius float32, computed before any explosion.'),
        'dot': a('Variant', '        float dot = 1f - (Tmp.v32.set(a).nor().dot(Tmp.v33.set(b).nor()) + 1f)/2f;', '1 - (nor(a) dot nor(b) + 1) / 2 float32; null when a or b null.'),
        'avg': a('Variant', '        Vec3 avg = Tmp.v31.set(b).add(a).scl(0.5f);', 'Tmp.v31 midpoint rescaled, aliasing points[1]; null when a or b null.'),
        'points': a('Array', '        points.addAll(Tmp.v33.set(b).setLength(scaledOutlineRad), Tmp.v31, Tmp.v34.set(a).setLength(scaledOutlineRad));', 'Shared points after clear and addAll b/avg/a; prior when a or b null.'),
        'tmp31': a('Vector3', '        Vec3 avg = Tmp.v31.set(b).add(a).scl(0.5f);', 'Final Tmp.v31 (avg), prior on early explosion.'),
        'tmp32': a('Vector3', '            batch.vertex(Tmp.bz3.valueAt(Tmp.v32, f).add(normal, stroke));', 'Final Tmp.v32: last Bezier valueAt (line plus stroke offset), partial on explosion.'),
        'tmp33': a('Vector3', '        points.addAll(Tmp.v33.set(b).setLength(scaledOutlineRad), Tmp.v31, Tmp.v34.set(a).setLength(scaledOutlineRad));', 'Final Tmp.v33, b at scaledOutlineRad.'),
        'tmp34': a('Vector3', '        points.addAll(Tmp.v33.set(b).setLength(scaledOutlineRad), Tmp.v31, Tmp.v34.set(a).setLength(scaledOutlineRad));', 'Final Tmp.v34, a at scaledOutlineRad.'),
        'color': a('Color', '            Tmp.c1.set(from).lerp(to, (f + Time.globalTime / timeScale) % 1f);', 'Final Tmp.c1: last lerped clamped color, from copy on to null, prior on from null.'),
        'thrown_error': a('Variant', '    public void drawArcLine(VertexBatch3D batch, Vec3 a, Vec3 b, Color from, Color to, float length, float timeScale, int pointCount, float stroke){', 'NullPointerException or descriptor throw name, else null.'),
        'thrown_stage': a('Variant', '    public void drawArcLine(VertexBatch3D batch, Vec3 a, Vec3 b, Color from, Color to, float length, float timeScale, int pointCount, float stroke){', 'a_set/b_set/color_set/color_lerp/batch_color/color/vertex/batch_flush/flush (line also gl_disable/gl_enable), else null.'),
        'normal': a('Vector3', '        normal.set(point1).sub(point2).crs(point2.x - point3.x, point2.y - point3.y, point2.z - point3.z).nor();', 'tmpNormal cross product normalized; prior on preamble explosion.'),
        'cull_face_enabled': a('bool', '        Gl.enable(Gl.cullFace);', 'Final cullFace state: false after disable/flush throw, true after enable.'),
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
        ('N2958', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2958', {})
    source_symbols.upsert_source_slice(GODOT, 'N2958', dict(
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
