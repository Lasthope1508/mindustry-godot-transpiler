"""Renderer.showLanding register (N2914, C8-49 SLOT-X2, canonical-only). Descriptor frame: the LaunchAnimator is a token, launchDuration/zoomLaunch are callee-result values and beginLaunch an op descriptor, each with a throw flag; launching/landTime/camerascale/targetscale are descriptor state. Assignment order is bug-faithful: launchAnimator and launching=false land before the duration read, so a null landCore throws NullPointerException with both already overwritten and landTime/camerascale keeping old values; a duration throw keeps the old landTime; beginLaunch(false) runs before the camerascale read, so its throw keeps the old camerascale while a zoom throw still has beginLaunch done. No input hides on this leg and targetscale is never touched. FREE-check at HEAD c6fa33a3: java_method exact/prefix/bare 0-hit, all six characteristic body literals and the declaration 0-hit in exact_exprs, registry stem and GD symbol 0-hit, planned files absent, N2914 free in ledger/GOAL/registry, ledger 2377 / registry 24382 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 127."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Renderer.java'
PROOF = '/root/C08RendererShowLandingProof'
OWNER = 'SourceRendererState.source_renderer_show_landing_state'
PREFIX = 'source_renderer_show_landing_state'
TESTS = ['test_c08_renderer_show_landing_registration', 'test_all_c08_renderer_show_landing_input_evidence_is_exact', 'test_renderer_show_landing_state', 'test_reference_graph_and_actual_c08_renderer_show_landing']
SLICE_SOURCES = ['core/src/mindustry/core/Renderer.java']
EXACT_EXPRS = ['    public void showLanding(LaunchAnimator landCore){', '        this.launchAnimator = landCore;', '        launching = false;', '        landTime = landCore.launchDuration();', '        landCore.beginLaunch(false);', '        camerascale = landCore.zoomLaunch();']
JAVA_METHOD = 'Renderer.showLanding(LaunchAnimator)'
JAVA_CLASS = 'mindustry.core.Renderer'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Renderer.showLanding(LaunchAnimator) Windows Godot proof -- debt in GOAL.md section 5: the N2914 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: landCore is a LaunchAnimator token, launchDuration/zoomLaunch callee-result values, beginLaunch an op descriptor, each with a throw flag. Owned generic lines not re-claimed: the blank line and the closing brace line; the shared assignment lines with showLaunch are claimed here first and that leg must defer them when it lands.', 'FREE-check at HEAD c6fa33a3: java_method exact/prefix/bare 0-hit, all six characteristic body literals and the declaration 0-hit in exact_exprs, registry stem and GD symbol 0-hit, planned files absent, N2914 free in ledger/GOAL/registry, ledger 2377 / registry 24382 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'land_core': a('Variant', '    public void showLanding(LaunchAnimator landCore){', 'Animator token assigned to launchAnimator first; null throws at the duration read after the assignment.'),
        'launch_duration': a('float', '        landTime = landCore.launchDuration();', 'landCore.launchDuration() callee result, read only for a non-null animator.'),
        'launch_duration_throws': a('bool', '        landTime = landCore.launchDuration();', 'Whether launchDuration throws; the old landTime is kept.'),
        'begin_launch_throws': a('bool', '        landCore.beginLaunch(false);', 'Whether beginLaunch(false) throws; the old camerascale is kept and zoomLaunch never runs.'),
        'zoom_launch': a('float', '        camerascale = landCore.zoomLaunch();', 'landCore.zoomLaunch() callee result assigned to camerascale last.'),
        'zoom_launch_throws': a('bool', '        camerascale = landCore.zoomLaunch();', 'Whether zoomLaunch throws after beginLaunch already ran; the old camerascale is kept.'),
        'previous_launch_animator': a('Variant', '    private @Nullable LaunchAnimator launchAnimator;', 'launchAnimator before the call, always overwritten, even by null.'),
        'previous_launching': a('bool', '    private boolean launching;', 'launching before the call, always overwritten with false.'),
        'previous_land_time': a('float', '    landTime,', 'landTime before the call, kept when the duration read throws.'),
        'previous_camerascale': a('float', '    camerascale = targetscale,', 'camerascale before the call, kept until zoomLaunch returns.'),
        'previous_targetscale': a('float', '    targetscale = Scl.scl(4),', 'targetscale before the call, never touched by this leg.'),
    }
    method_outputs = {
        'ops': a('Array', '        landCore.beginLaunch(false);', 'Ordered descriptor ops attempted: launch_duration, begin_launch with false, zoom_launch, stopping at the throwing stage; no hide ops on this leg.'),
        'launch_animator': a('Variant', '        this.launchAnimator = landCore;', 'launchAnimator after the call, always the passed landCore, null included.'),
        'launching': a('bool', '        launching = false;', 'launching after the call, always false, even on the null throw.'),
        'land_time': a('float', '        landTime = landCore.launchDuration();', 'landTime after the call: float32 duration on success, the old value when the duration read throws.'),
        'camerascale': a('float', '        camerascale = landCore.zoomLaunch();', 'camerascale after the call: float32 zoom value on success, the old value on any earlier throw.'),
        'targetscale': a('float', '    targetscale = Scl.scl(4),', 'targetscale after the call, always unchanged.'),
        'launch_duration_called': a('bool', '        landTime = landCore.launchDuration();', 'True when the duration read is attempted, including the null throw.'),
        'begin_launch_called': a('bool', '        landCore.beginLaunch(false);', 'True when beginLaunch(false) is invoked, after landTime is assigned.'),
        'zoom_launch_called': a('bool', '        camerascale = landCore.zoomLaunch();', 'True when zoomLaunch is invoked, after beginLaunch returns.'),
        'thrown_error': a('Variant', '        landTime = landCore.launchDuration();', 'NullPointerException for a null landCore, the stage throw token otherwise, else null.'),
        'thrown_stage': a('Variant', '        landTime = landCore.launchDuration();', 'launch_duration, begin_launch or zoom_launch when the throw happens, else null.'),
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
        ('N2914', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2914', {})
    source_symbols.upsert_source_slice(GODOT, 'N2914', dict(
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
