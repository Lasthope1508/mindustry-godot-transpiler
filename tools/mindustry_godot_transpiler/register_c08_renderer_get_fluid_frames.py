"""Renderer.getFluidFrames() (N2765, bundled).

Renderer.getFluidFrames() is one of the five Renderer small
state methods of N2765 (research C8-37 SLOT-B8,
Tier B, canonical-only -- core/ has no /type/,
nothing mirrors into the type JSONs).

Main-thread decision 2026-12-14: SLOT-B8 is NOT withdrawn to C11 -- settings flag, delegate and frames descriptor are verifiable runtime state and SourceRendererState precedent exists.

Frame: fluid-frames descriptor: present flag, first-frame texture disposed flag and current/loaded frame tokens by identity; guard short-circuits (null never reads disposed flag, guard_evaluated pins it), either leg emits the load_fluid_frames descriptor op and returns the loaded token, healthy field returns the current token untouched.

GD home: stem convention -- renderer_* in
SourceRendererState.gd; inserted in Java order
around existing siblings. Canonical-only, no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 75d43ade (2026-12-14) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator), the
decl+body pair 0-hit in every slice's exact_exprs,
the registry has 0 `source_renderer_get_fluid_frames_state` symbols,
planned files absent, and the GD symbol 0-hit
before this slice.

Bundled-slice note: this script registers ONLY
Renderer.getFluidFrames(). The other four methods of the
bundle have their own register scripts and merge
into the SAME N2765 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N2585 precedent); the merge
is idempotent and order preserving, so the scripts
run in bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Renderer.java'
PROOF = '/root/C08RendererGetFluidFramesProof'
OWNER = 'SourceRendererState.source_renderer_get_fluid_frames_state'
TESTS = ['test_c08_renderer_get_fluid_frames_registration', 'test_all_c08_renderer_get_fluid_frames_input_evidence_is_exact', 'test_renderer_get_fluid_frames_state', 'test_reference_graph_and_actual_c08_renderer_get_fluid_frames']
SLICE_SOURCES = [
    'core/src/mindustry/core/Renderer.java',
]
EXACT_EXPRS = ['    public TextureRegion[][] getFluidFrames(){', '        if(fluidFrames == null || fluidFrames[0][0].texture.isDisposed()){', '            loadFluidFrames();', '        return fluidFrames;']
JAVA_METHOD = 'Renderer.getFluidFrames()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['Renderer.getFluidFrames() Windows Godot proof -- debt in GOAL.md section 5: the N2765 proof runs headless on Linux here and waits for a Windows Godot run.', 'Renderer.getFluidFrames() is CLEAN, verified FREE-check 6 steps at HEAD 75d43ade (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator), decl+body pair 0-hit in ledger exact_exprs (the shared dispose decl line with Control.dispose() N2764 is decl-share only, bodies differ), registry 0 source_renderer_get_fluid_frames_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame (research C8-37 SLOT-B8): fluid-frames descriptor: present flag, first-frame texture disposed flag and current/loaded frame tokens by identity; guard short-circuits (null never reads disposed flag, guard_evaluated pins it), either leg emits the load_fluid_frames descriptor op and returns the loaded token, healthy field returns the current token untouched.', 'Main-thread decision 2026-12-14: SLOT-B8 is NOT withdrawn to C11 -- settings flag, delegate and frames descriptor are verifiable runtime state and SourceRendererState precedent exists.', "Bundled-slice note: this script registers ONLY Renderer.getFluidFrames(). The other four methods of the N2765 bundle (Renderer.getFluidFrames(), Renderer.updateAllDarkness(), Renderer.dispose(), Renderer.resume(), Renderer.toggleBloom(boolean)) have their own register scripts and merge into the SAME N2765 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- renderer_* in SourceRendererState.gd; functions inserted in Java order around existing siblings (getFluidFrames 144 and updateAllDarkness 251 before isCutscene 257, dispose 266/resume 271/toggleBloom 291 between landScale 261 and scaleCamera 508). Canonical-only: core/ has no /type/, no mirror.']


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
        'fluid_frames_present': a('bool', '    public TextureRegion[][] getFluidFrames(){', 'fluidFrames non-null flag (guard leg 1).'),
        'first_texture_disposed': a('bool', '        if(fluidFrames == null || fluidFrames[0][0].texture.isDisposed()){', 'fluidFrames[0][0].texture.isDisposed() flag (guard leg 2).'),
        'fluid_frames': a('Variant', '        return fluidFrames;', 'Current fluidFrames token returned when healthy.'),
        'loaded_fluid_frames': a('Variant', '            loadFluidFrames();', 'Frame token loadFluidFrames() leaves in the field.'),
    }
    method_outputs = {
        'fluid_frames': a('Variant', '        return fluidFrames;', 'Returned frame token (current or loaded, by identity).'),
        'ops': a('Array', '            loadFluidFrames();', 'Descriptor ops: load_fluid_frames only on reload.'),
        'reloaded': a('bool', '            loadFluidFrames();', 'True when loadFluidFrames() ran.'),
        'guard_evaluated': a('int', '        if(fluidFrames == null || fluidFrames[0][0].texture.isDisposed()){', 'Guard legs evaluated before short-circuit (1-2).'),
    }
    return method_inputs, method_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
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
        ('N2765', OWNER, 'source_renderer_get_fluid_frames_state', JAVA_FILE, 'mindustry.core.Renderer', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Renderer.getFluidFrames() state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Renderer.getFluidFrames() state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2765', {})
    source_symbols.upsert_source_slice(GODOT, 'N2765', dict(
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
