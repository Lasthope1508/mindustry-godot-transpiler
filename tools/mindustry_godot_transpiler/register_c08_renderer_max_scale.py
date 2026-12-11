"""Renderer.maxScale() (N2671, bundled).

Renderer.maxScale() (Renderer.java:526-529) branches on control.input.logicCutscene and returns Mathf.round(Scl.scl(...)) as float. Frame as minScale. arc Mathf.round(float) is round-half-up ((int)(value + 16384.5) - 16384, arc Mathf.java:500-502), modeled in GD as floor(value + 0.5) for these positive scales.

NOT a twin-register: java_method `Renderer.maxScale()` is 0-hit in the ledger and every
distinctive body line is 0-hit in ledger exact_exprs (main-thread
FREE-check plus body-literal check at HEAD 55fda52c); shared decl or
class lines are decl-share, not a body twin. One slice source for the
method itself: core/src/mindustry/core/Renderer.java (canonical-only bundle -- no /type/ java_source,
no mirror contract).

Bundled-slice note: this script registers ONLY Renderer.maxScale(). The other eight
methods of N2671 have their own register scripts and merge into the
SAME N2671 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999 precedent); the merge
is idempotent and order preserving, so the scripts run in draft order.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Renderer.java'
PROOF = '/root/C08RendererMaxScaleProof'
OWNER = 'SourceRendererState.source_renderer_max_scale_state'
TESTS = ['test_c08_renderer_max_scale_registration', 'test_all_c08_renderer_max_scale_input_evidence_is_exact', 'test_renderer_max_scale_state', 'test_reference_graph_and_actual_c08_renderer_max_scale']
SLICE_SOURCES = ['core/src/mindustry/core/Renderer.java']
EXACT_EXPRS = ['    public float maxScale(){', '        if(control.input.logicCutscene) return Mathf.round(Scl.scl(maxZoom));', '        return Mathf.round(Scl.scl(maxZoomInGame));']
JAVA_METHOD = 'Renderer.maxScale()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Renderer.maxScale() Windows Godot proof -- debt in GOAL.md section 5: the N2671 proof runs headless on Linux here and waits for a Windows Godot run.', 'Renderer.maxScale() is CLEAN, verified at HEAD 55fda52c: java_method `Renderer.maxScale()` is 0-hit in the ledger, every distinctive body line is 0-hit in ledger exact_exprs, and the registry has 0 `source_renderer_max_scale` symbols before this slice. No twin-register needed.', 'Frame (C8-32 SLOT-A1): Renderer.maxScale() (Renderer.java:526-529) branches on control.input.logicCutscene and returns Mathf.round(Scl.scl(...)) as float. Frame as minScale. arc Mathf.round(float) is round-half-up ((int)(value + 16384.5) - 16384, arc Mathf.java:500-502), modeled in GD as floor(value + 0.5) for these positive scales.', 'The other eight methods of the N2671 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Renderer.maxScale().', 'Canonical-only bundle: no /type/ java_source among the nine methods, so no mirror contract is created for N2671.']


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
        'logic_cutscene': a('bool', '        if(control.input.logicCutscene) return Mathf.round(Scl.scl(maxZoom));', 'The precomputed control.input.logicCutscene flag (Renderer.java:527).'),
        'max_zoom': a('float', '    public float minZoom = 1.5f, maxZoom = 6f;', 'The cutscene max zoom field (Renderer.java:45, default 6).'),
        'max_zoom_in_game': a('float', '    public float minZoomInGame = 0.5f, maxZoomInGame = 6f;', 'The in-game max zoom field (Renderer.java:48, default 6; settings-adjusted at Renderer.java:173).'),
        'scl': a('float', '        if(control.input.logicCutscene) return Mathf.round(Scl.scl(maxZoom));', 'The precomputed arc Scl static scale factor: Scl.scl(amount) returns amount * scl * debugScale (arc Scl.java:37).'),
        'debug_scale': a('float', '        if(control.input.logicCutscene) return Mathf.round(Scl.scl(maxZoom));', 'The precomputed arc Scl debugScale factor (arc Scl.java:37).'),
    }
    method_outputs = {
        'max_scale': a('float', '        return Mathf.round(Scl.scl(maxZoomInGame));', 'Mathf.round of Scl.scl(maxZoom) in a logic cutscene, else of Scl.scl(maxZoomInGame) (Renderer.java:527-528), returned as float. arc Mathf.round(float) is round-half-up: (int)(value + BIG_ENOUGH_ROUND) - BIG_ENOUGH_INT (arc Mathf.java:500-502).'),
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
        ('N2671', OWNER, 'source_renderer_max_scale', JAVA_FILE, 'mindustry.core.Renderer', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Renderer.maxScale() state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Renderer.maxScale() state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2671', {})
    source_symbols.upsert_source_slice(GODOT, 'N2671', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.Renderer'),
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
