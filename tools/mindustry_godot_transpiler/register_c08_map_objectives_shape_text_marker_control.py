"""MapObjectives.ShapeTextMarker.control(LMarkerControl, double, double, double) register (N2707, bundled).

MapObjectives.ShapeTextMarker.control(LMarkerControl, double, double, double) is one of the six bundled Marker control base-to-Text methods of N2707 (batch C8-46, C8-34 SLOT-B9, Tier B, canonical-only).
Frame (draft C8-34 SLOT-B9): marker descriptor with base/pos fields plus font_size, text_height, text_align, line_align, flags (byte), radius, rotation, color {r,g,b,a}, sides; super chain first, p1 switch (fontSize/textHeight/radius/rotation float32 casts, textAlign/lineAlign/shape int casts truncating toward zero, outline/labelFlags Pack.bitmask with flagOutline=2/flagBackground=1 wrapped to a signed byte, color.fromDouble takes the low 32 bits of the double as RRGGBBAA), p2 labelFlags sets flagOutline.

NOT a twin-register: java_method `MapObjectives.ShapeTextMarker.control(LMarkerControl, double, double, double)` is 0-hit in the ledger and the distinctive body lines are 0-hit in ledger exact_exprs (main-thread FREE-check plus body-literal check at HEAD 3dd97b85). The identical control decl across the six inner classes is decl-share within one Java file, not a twin. One slice source for the method itself: core/src/mindustry/game/MapObjectives.java.

Bundled-slice note: this script registers ONLY MapObjectives.ShapeTextMarker.control(LMarkerControl, double, double, double). The other five methods of N2707 (MapObjectives.ObjectiveMarker.control(LMarkerControl, double, double, double), MapObjectives.PosMarker.control(LMarkerControl, double, double, double), MapObjectives.PointMarker.control(LMarkerControl, double, double, double), MapObjectives.ShapeMarker.control(LMarkerControl, double, double, double), MapObjectives.TextMarker.control(LMarkerControl, double, double, double)) have their own register scripts and merge into the SAME N2707 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. Canonical-only: java_source game/MapObjectives.java has no /type/, so no type mirror contract.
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
PROOF = '/root/C08MapObjectivesShapeTextMarkerControlProof'
OWNER = 'SourceMapObjectivesState.source_map_objectives_shape_text_marker_control_state'
PREFIX = 'source_map_objectives_shape_text_marker_control'
TESTS = ['test_c08_map_objectives_shape_text_marker_control_registration', 'test_all_c08_map_objectives_shape_text_marker_control_input_evidence_is_exact', 'test_map_objectives_shape_text_marker_control_state', 'test_reference_graph_and_actual_c08_map_objectives_shape_text_marker_control']
SLICE_SOURCES = ['core/src/mindustry/game/MapObjectives.java']
EXACT_EXPRS = ['        public void control(LMarkerControl type, double p1, double p2, double p3){', '            super.control(type, p1, p2, p3);', '                    case fontSize -> fontSize = (float)p1;', '                    case textHeight -> textHeight = (float)p1;', '                    case textAlign -> textAlign = (int)p1;', '                    case lineAlign -> lineAlign = (int)p1;', '                    case outline -> flags = (byte)Pack.bitmask(flags, WorldLabel.flagOutline, !Mathf.equal((float)p1, 0f));', '                    case labelFlags -> flags = (byte)Pack.bitmask(flags, WorldLabel.flagBackground, !Mathf.equal((float)p1, 0f));', '                    case radius -> radius = (float)p1;', '                    case rotation -> rotation = (float)p1;', '                    case color -> color.fromDouble(p1);', '                    case shape -> sides = (int)p1;', '                    case labelFlags -> flags = (byte)Pack.bitmask(flags, WorldLabel.flagOutline, !Mathf.equal((float)p2, 0f));']
JAVA_METHOD = 'MapObjectives.ShapeTextMarker.control(LMarkerControl, double, double, double)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['MapObjectives.ShapeTextMarker.control(LMarkerControl, double, double, double) Windows Godot proof -- debt in GOAL.md section 5: the N2707 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapObjectives.ShapeTextMarker.control(LMarkerControl, double, double, double) is CLEAN, verified at HEAD 3dd97b85: java_method is 0-hit in the ledger (whitespace-normalized), the distinctive body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_map_objectives_shape_text_marker_control` symbols before this slice. No twin-register needed: the six control decl lines and several case lines are identical across the bundle classes (decl-share / generic case-share within one Java file), but no earlier slice owns any of them and each decl+last-statement pair is distinct.', 'Frame (C8-34 SLOT-B9): marker descriptor with base/pos fields plus font_size, text_height, text_align, line_align, flags (byte), radius, rotation, color {r,g,b,a}, sides; super chain first, p1 switch (fontSize/textHeight/radius/rotation float32 casts, textAlign/lineAlign/shape int casts truncating toward zero, outline/labelFlags Pack.bitmask with flagOutline=2/flagBackground=1 wrapped to a signed byte, color.fromDouble takes the low 32 bits of the double as RRGGBBAA), p2 labelFlags sets flagOutline. GD returns the mutated marker copy in the Dictionary envelope and never mutates frame inputs. NaN checks are Double.isNaN in Java; GD uses is_nan per parameter.', 'The other five methods of the N2707 bundle (MapObjectives.ObjectiveMarker.control(LMarkerControl, double, double, double), MapObjectives.PosMarker.control(LMarkerControl, double, double, double), MapObjectives.PointMarker.control(LMarkerControl, double, double, double), MapObjectives.ShapeMarker.control(LMarkerControl, double, double, double), MapObjectives.TextMarker.control(LMarkerControl, double, double, double)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY MapObjectives.ShapeTextMarker.control(LMarkerControl, double, double, double).', 'Canonical-only bundle: java_source is game/MapObjectives.java (no /type/), so no type mirror contract is created for N2707.']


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
        'marker': a('Dictionary', '        public void control(LMarkerControl type, double p1, double p2, double p3){', 'Marker descriptor with the class fields this control body can mutate.'),
        'type': a('String', '        public void control(LMarkerControl type, double p1, double p2, double p3){', 'LMarkerControl enum name.'),
        'p1': a('float', '            super.control(type, p1, p2, p3);', 'First control parameter (double; NaN means absent).'),
        'p2': a('float', '        public void control(LMarkerControl type, double p1, double p2, double p3){', 'Second control parameter (double; NaN means absent).'),
        'p3': a('float', '        public void control(LMarkerControl type, double p1, double p2, double p3){', 'Third control parameter (double; NaN means absent).'),
    }
    method_outputs = {
        'marker': a('Dictionary', '                    case labelFlags -> flags = (byte)Pack.bitmask(flags, WorldLabel.flagOutline, !Mathf.equal((float)p2, 0f));', 'Mutated marker descriptor copy after control.'),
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
        ('N2707', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2707', {})
    source_symbols.upsert_source_slice(GODOT, 'N2707', dict(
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
