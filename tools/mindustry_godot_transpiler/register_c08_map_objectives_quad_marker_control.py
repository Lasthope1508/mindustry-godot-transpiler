"""MapObjectives.QuadMarker.control(LMarkerControl, double, double, double) register (N2721, bundled).

MapObjectives.QuadMarker.control(LMarkerControl, double, double, double) is one of the six bundled Marker control Line/Texture/Quad + setText/setPos methods of N2721 (batch C8-49, C8-35 SLOT-B7, Tier B, canonical-only).
Frame (draft C8-35 SLOT-B7): marker descriptor with base fields plus vertices (24 floats); ObjectiveMarker super only (no pos legs), color writes the fromDouble/toFloatBits packed float into all four vertex color slots, posi delegates to the setPos model in this slice, uvi to a setUv model with frame-precomputed headless flag and fetched-region descriptor (the setTexture/atlas resolution Java would do first is frame-side, not ported), colori to the setColor model. Bug-faithful: the p2 pos leg writes vertices[1] from p1, not p2, so a NaN p1 with a set p2 writes NaN there -- pinned in the proof.

NOT a twin-register: java_method `MapObjectives.QuadMarker.control(LMarkerControl, double, double, double)` is 0-hit in the ledger and the distinctive body lines are 0-hit in ledger exact_exprs (FREE-check at HEAD db633674). setUv/setColor are private helpers modeled inside this control port; they are not separate slice methods. One slice source for the method itself: core/src/mindustry/game/MapObjectives.java.

Bundled-slice note: this script registers ONLY MapObjectives.QuadMarker.control(LMarkerControl, double, double, double). The other five methods of N2721 (MapObjectives.ShapeTextMarker.setText(String, boolean), MapObjectives.TextMarker.setText(String, boolean), MapObjectives.LineMarker.control(LMarkerControl, double, double, double), MapObjectives.TextureMarker.control(LMarkerControl, double, double, double), MapObjectives.QuadMarker.control(LMarkerControl, double, double, double), MapObjectives.QuadMarker.setPos(int, double, double)) have their own register scripts and merge into the SAME N2721 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. Canonical-only: java_source game/MapObjectives.java has no /type/, so no type mirror contract.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/MapObjectives.java'
JAVA_CLASS = 'mindustry.game.MapObjectives'
PROOF = '/root/C08MapObjectivesQuadMarkerControlProof'
OWNER = 'SourceMapObjectivesState.source_map_objectives_quad_marker_control_state'
PREFIX = 'source_map_objectives_quad_marker_control'
TESTS = ['test_c08_map_objectives_quad_marker_control_registration', 'test_all_c08_map_objectives_quad_marker_control_input_evidence_is_exact', 'test_map_objectives_quad_marker_control_state', 'test_reference_graph_and_actual_c08_map_objectives_quad_marker_control']
SLICE_SOURCES = ['core/src/mindustry/game/MapObjectives.java']
EXACT_EXPRS = ['        public void control(LMarkerControl type, double p1, double p2, double p3){', '            super.control(type, p1, p2, p3);', '                        float col = Tmp.c1.fromDouble(p1).toFloatBits();', '                        for(int i = 0; i < 4; i++) vertices[i * 6 + 2] = col;', '                    case pos -> vertices[0] = (float)p1 * tilesize;', '                    case posi -> setPos((int)p1, p2, p3);', '                    case uvi -> setUv((int)p1, p2, p3);', '                    case pos -> vertices[1] = (float)p1 * tilesize;', '                    case colori -> setColor((int)p1, p2);']
JAVA_METHOD = 'MapObjectives.QuadMarker.control(LMarkerControl, double, double, double)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['MapObjectives.QuadMarker.control(LMarkerControl, double, double, double) Windows Godot proof -- debt in GOAL.md section 5: the N2721 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapObjectives.QuadMarker.control(LMarkerControl, double, double, double) is CLEAN, verified at HEAD db633674: java_method is 0-hit in the ledger (whitespace-normalized, shorthand and raw-type forms checked), the distinctive body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_map_objectives_quad_marker_control` symbols before this slice. No twin-register needed. setUv/setColor are private helpers modeled inside this control port; they are not separate slice methods.', 'Frame (C8-35 SLOT-B7): marker descriptor with base fields plus vertices (24 floats); ObjectiveMarker super only (no pos legs), color writes the fromDouble/toFloatBits packed float into all four vertex color slots, posi delegates to the setPos model in this slice, uvi to a setUv model with frame-precomputed headless flag and fetched-region descriptor (the setTexture/atlas resolution Java would do first is frame-side, not ported), colori to the setColor model. Bug-faithful: the p2 pos leg writes vertices[1] from p1, not p2, so a NaN p1 with a set p2 writes NaN there -- pinned in the proof. GD returns the mutated marker copy in the Dictionary envelope and never mutates frame inputs. NaN checks are Double.isNaN in Java; GD uses is_nan per parameter.', 'The other five methods of the N2721 bundle (MapObjectives.ShapeTextMarker.setText(String, boolean), MapObjectives.TextMarker.setText(String, boolean), MapObjectives.LineMarker.control(LMarkerControl, double, double, double), MapObjectives.TextureMarker.control(LMarkerControl, double, double, double), MapObjectives.QuadMarker.control(LMarkerControl, double, double, double), MapObjectives.QuadMarker.setPos(int, double, double)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY MapObjectives.QuadMarker.control(LMarkerControl, double, double, double).', 'Canonical-only bundle: java_source is game/MapObjectives.java (no /type/), so no type mirror contract is created for N2721.']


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
        'marker': a('Dictionary', '        public void control(LMarkerControl type, double p1, double p2, double p3){', 'Marker descriptor with base fields plus vertices (24 floats).'),
        'type': a('String', '        public void control(LMarkerControl type, double p1, double p2, double p3){', 'LMarkerControl enum name.'),
        'p1': a('float', '        public void control(LMarkerControl type, double p1, double p2, double p3){', 'First control parameter (double; NaN means absent).'),
        'p2': a('float', '        public void control(LMarkerControl type, double p1, double p2, double p3){', 'Second control parameter (double; NaN means absent).'),
        'p3': a('float', '        public void control(LMarkerControl type, double p1, double p2, double p3){', 'Third control parameter (double; NaN means absent).'),
        'headless': a('bool', '        public void control(LMarkerControl type, double p1, double p2, double p3){', 'Frame headless flag for the setUv leg.'),
        'region': a('Dictionary', '        public void control(LMarkerControl type, double p1, double p2, double p3){', 'Frame-precomputed fetched region {u,u2,v,v2,clamp_u,clamp_v}.'),
    }
    method_outputs = {
        'marker': a('Dictionary', '                    case colori -> setColor((int)p1, p2);', 'Mutated marker descriptor copy.'),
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
        ('N2721', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2721', {})
    source_symbols.upsert_source_slice(GODOT, 'N2721', dict(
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
