"""Maps.createNewPreview(Map, Cons<Exception>) (N2803, bundled).

Maps.createNewPreview(Map, Cons<Exception>) is one of the six methods of N2803
(research C8-39 SLOT-B8, canonical-only --
maps/ has no /type/, nothing mirrors into the type
JSONs).

MAIN THREAD XÁC NHẬN conditional file-descriptor frame khi cấp số 2026-12-16 (tiền lệ N2723/N2790/N2793); Map.rules(Rules) F2-adjacent ĐƯỢC XÁC NHẬN RIÊNG: JsonIO chỉ callee-result + tags hack mô hình descriptor, KHÔNG port thân F2 (cùng hình dạng readMeta N2797/writeRules N2796) -- recorded here and in deferred.

Frame: file descriptor; synchronous generatePreview + texture, async writePng/writeCache with dispose in finally (png failure skips cache), generate failure calls failed callback and logs verbatim.

GD home: stem convention -- SourceMapsState.gd in Java order (create_new_preview after queueNewPreview 412, before writeCache 438).

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD ad330384 (2026-12-16) verified the
java_method exact 0-hit in the ledger
(whitespace-normalized, `(` terminator; prefix hits
are other overloads N2763 saveMap 1-arg / N2784
rules() 0-arg), the decl+body pair 0-hit in
every slice's exact_exprs, the registry has 0
`source_maps_create_new_preview_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
Maps.createNewPreview(Map, Cons<Exception>). The other methods of the bundle have their
own register scripts and merge into the SAME
N2803 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/Maps.java'
PROOF = '/root/C08MapsCreateNewPreviewProof'
OWNER = 'SourceMapsState.source_maps_create_new_preview_state'
TESTS = ['test_c08_maps_create_new_preview_registration', 'test_all_c08_maps_create_new_preview_input_evidence_is_exact', 'test_maps_create_new_preview_state', 'test_reference_graph_and_actual_c08_maps_create_new_preview']
SLICE_SOURCES = [
    'core/src/mindustry/maps/Maps.java',
]
EXACT_EXPRS = ['    private void createNewPreview(Map map, Cons<Exception> failed){', '            Pixmap pix = MapIO.generatePreview(map);', '            map.texture = new Texture(pix);', '                    map.previewFile().writePng(pix);', '                    writeCache(map);', '                    pix.dispose();', '            failed.get(e);', '            Log.err("Failed to generate preview!", e);']
JAVA_METHOD = 'Maps.createNewPreview(Map, Cons<Exception>)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Maps.createNewPreview(Map, Cons<Exception>) Windows Godot proof -- debt in GOAL.md section 5: the N2803 proof runs headless on Linux here and waits for a Windows Godot run.', 'Maps.createNewPreview(Map, Cons<Exception>) is CLEAN, verified FREE-check 6 steps at HEAD ad330384 (2026-12-16): java_method exact 0-hit (whitespace-normalized, `(` terminator; prefix hits are other overloads N2763/N2784), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_maps_create_new_preview_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: file descriptor; synchronous generatePreview + texture, async writePng/writeCache with dispose in finally (png failure skips cache), generate failure calls failed callback and logs verbatim. MAIN THREAD XÁC NHẬN conditional file-descriptor frame khi cấp số 2026-12-16 (tiền lệ N2723/N2790/N2793); Map.rules(Rules) F2-adjacent ĐƯỢC XÁC NHẬN RIÊNG: JsonIO chỉ callee-result + tags hack mô hình descriptor, KHÔNG port thân F2 (cùng hình dạng readMeta N2797/writeRules N2796) -- recorded here and in deferred. (research C8-39 SLOT-B8)', 'Canonical-only slice: maps/ has no /type/ segment, so nothing mirrors into the type JSONs.', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2803 bundle (Maps.load(), Maps.saveMap(ObjectMap<String, String>, boolean), Maps.importMap(Fi), Maps.loadPreviews(), Maps.createNewPreview(Map, Cons<Exception>), Map.rules(Rules)) have their own register scripts and merge into the SAME N2803 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; '); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- SourceMapsState.gd in Java order (create_new_preview after queueNewPreview 412, before writeCache 438). Canonical-only: maps/ has no /type/, no mirror.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'map_name': a('String', '            Pixmap pix = MapIO.generatePreview(map);', 'The map descriptor name.'),
        'preview_path': a('String', '                    map.previewFile().writePng(pix);', 'The map.previewFile() path descriptor.'),
        'generate_throws': a('bool', '            failed.get(e);', 'Whether generatePreview throws.'),
        'error': a('String', '            Log.err("Failed to generate preview!", e);', 'The generate failure descriptor.'),
        'write_png_throws': a('bool', '                    map.previewFile().writePng(pix);', 'Whether the async writePng throws.'),
        'write_cache_throws': a('bool', '                    writeCache(map);', 'Whether the async writeCache throws.'),
    }
    method_outputs = {
        'ops': a('Array', '            map.texture = new Texture(pix);', 'Synchronous descriptor ops.'),
        'async_ops': a('Array', '                    pix.dispose();', 'Async submit ops with finally dispose.'),
        'texture_set': a('bool', '            map.texture = new Texture(pix);', 'Whether map.texture was assigned.'),
        'failed_called': a('bool', '            failed.get(e);', 'Whether the failed callback ran.'),
        'disposed': a('bool', '                    pix.dispose();', 'Whether the pixmap dispose finally ran.'),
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
        ('N2803', OWNER, 'source_maps_create_new_preview_state', JAVA_FILE, 'mindustry.maps.Maps', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Maps.createNewPreview(Map, Cons<Exception>) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Maps.createNewPreview(Map, Cons<Exception>) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2803', {})
    source_symbols.upsert_source_slice(GODOT, 'N2803', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.Maps'),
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
