"""Renderer.showLaunch register (N2915, C8-49 SLOT-X3, canonical-only). Descriptor frame like N2914: the three input hides are ops descriptors with throw flags, the LaunchAnimator is a token, launchDuration a callee-result value and beginLaunch an op, each with a throw flag; launching/landTime/camerascale/targetscale are descriptor state. Order is bug-faithful: config.hideConfig, planConfig.hide and inv.hide run before any field assignment, so a hide throw keeps every field at its old value and later hides never run; only then launchAnimator and launching=true land, so a null landCore throws NullPointerException at the duration read with the hides done and both fields overwritten while landTime keeps its old value; beginLaunch(true) is the last call. camerascale is never assigned on this leg (asymmetric with showLanding N2914) and targetscale is never touched. FREE-check at HEAD 6ae46b88: java_method exact/prefix/bare 0-hit, declaration and characteristic lines planConfig.hide/inv.hide/launching=true/beginLaunch(true) 0-hit in exact_exprs, registry stem and GD symbol 0-hit, planned files absent, N2915 free in ledger/GOAL/registry/git log, ledger 2378 / registry 24404 before slice. Owned lines not re-claimed: control.input.config.hideConfig(); owned by N1919 (deselect), this.launchAnimator = landCore; and landTime = landCore.launchDuration(); claimed by N2914 showLanding -- all three deferred here. Canonical-only (core/ source, no /type/), mirror contracts untouched at 127."""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Renderer.java'
PROOF = '/root/C08RendererShowLaunchProof'
OWNER = 'SourceRendererState.source_renderer_show_launch_state'
PREFIX = 'source_renderer_show_launch_state'
TESTS = ['test_c08_renderer_show_launch_registration', 'test_all_c08_renderer_show_launch_input_evidence_is_exact', 'test_renderer_show_launch_state', 'test_reference_graph_and_actual_c08_renderer_show_launch']
SLICE_SOURCES = ['core/src/mindustry/core/Renderer.java']
EXACT_EXPRS = ['    public void showLaunch(LaunchAnimator landCore){', '        control.input.planConfig.hide();', '        control.input.inv.hide();', '        launching = true;', '        landCore.beginLaunch(true);']
JAVA_METHOD = 'Renderer.showLaunch(LaunchAnimator)'
JAVA_CLASS = 'mindustry.core.Renderer'

# DEFERRED is defined locally (never import from another register).
DEFERRED = ['Renderer.showLaunch(LaunchAnimator) Windows Godot proof -- debt in GOAL.md section 5: the N2915 proof runs headless on Linux here and waits for a Windows Godot run.', 'Descriptor frame: three input hides are ops descriptors, landCore is a LaunchAnimator token, launchDuration a callee-result value, beginLaunch an op descriptor, each with a throw flag. Owned lines not re-claimed: control.input.config.hideConfig(); owned by N1919; this.launchAnimator = landCore; and landTime = landCore.launchDuration(); claimed by N2914 showLanding; the blank lines and the closing brace line are generic.', 'FREE-check at HEAD 6ae46b88: java_method exact/prefix/bare 0-hit, declaration and characteristic lines 0-hit in exact_exprs, registry stem and GD symbol 0-hit, planned files absent, N2915 free in ledger/GOAL/registry/git log, ledger 2378 / registry 24404 before slice. Canonical-only (core/ source, no /type/), mirror contracts untouched at 127.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'land_core': a('Variant', '    public void showLaunch(LaunchAnimator landCore){', 'Animator token assigned to launchAnimator after the hides; null throws at the duration read after the assignment.'),
        'hide_config_throws': a('bool', '        control.input.config.hideConfig();', 'Whether config.hideConfig throws first; no later hide runs and every field keeps its old value.'),
        'hide_plan_config_throws': a('bool', '        control.input.planConfig.hide();', 'Whether planConfig.hide throws second; inv.hide never runs and every field keeps its old value.'),
        'hide_inv_throws': a('bool', '        control.input.inv.hide();', 'Whether inv.hide throws third; no field is assigned yet.'),
        'launch_duration': a('float', '        landTime = landCore.launchDuration();', 'landCore.launchDuration() callee result, read only for a non-null animator after the hides.'),
        'launch_duration_throws': a('bool', '        landTime = landCore.launchDuration();', 'Whether launchDuration throws; the old landTime is kept.'),
        'begin_launch_throws': a('bool', '        landCore.beginLaunch(true);', 'Whether beginLaunch(true), the last call, throws after landTime is assigned.'),
        'previous_launch_animator': a('Variant', '    private @Nullable LaunchAnimator launchAnimator;', 'launchAnimator before the call, kept on a hide throw, overwritten after the hides.'),
        'previous_launching': a('bool', '    private boolean launching;', 'launching before the call, kept on a hide throw, overwritten with true after the hides.'),
        'previous_land_time': a('float', '    landTime,', 'landTime before the call, kept until the duration read returns.'),
        'previous_camerascale': a('float', '    camerascale = targetscale,', 'camerascale before the call, never assigned on this leg.'),
        'previous_targetscale': a('float', '    targetscale = Scl.scl(4),', 'targetscale before the call, never touched by this leg.'),
    }
    method_outputs = {
        'ops': a('Array', '        control.input.planConfig.hide();', 'Ordered descriptor ops attempted: hide_config, hide_plan_config, hide_inv, launch_duration, begin_launch with true, stopping at the throwing stage.'),
        'launch_animator': a('Variant', '        this.launchAnimator = landCore;', 'launchAnimator after the call: the old value on a hide throw, else the passed landCore, null included.'),
        'launching': a('bool', '        launching = true;', 'launching after the call: the old value on a hide throw, else true, even on the null throw.'),
        'land_time': a('float', '        landTime = landCore.launchDuration();', 'landTime after the call: float32 duration on success, the old value on any earlier throw.'),
        'camerascale': a('float', '    camerascale = targetscale,', 'camerascale after the call, always unchanged on this leg.'),
        'targetscale': a('float', '    targetscale = Scl.scl(4),', 'targetscale after the call, always unchanged.'),
        'hide_config_called': a('bool', '        control.input.config.hideConfig();', 'True when config.hideConfig is invoked, always first.'),
        'hide_plan_config_called': a('bool', '        control.input.planConfig.hide();', 'True when planConfig.hide is invoked, after hideConfig returns.'),
        'hide_inv_called': a('bool', '        control.input.inv.hide();', 'True when inv.hide is invoked, after planConfig.hide returns.'),
        'launch_duration_called': a('bool', '        landTime = landCore.launchDuration();', 'True when the duration read is attempted, after all hides and both assignments.'),
        'begin_launch_called': a('bool', '        landCore.beginLaunch(true);', 'True when beginLaunch(true) is invoked, after landTime is assigned.'),
        'thrown_error': a('Variant', '        landTime = landCore.launchDuration();', 'NullPointerException for a null landCore, the stage throw token otherwise, else null.'),
        'thrown_stage': a('Variant', '        landTime = landCore.launchDuration();', 'hide_config, hide_plan_config, hide_inv, launch_duration or begin_launch when the throw happens, else null.'),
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
        ('N2915', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2915', {})
    source_symbols.upsert_source_slice(GODOT, 'N2915', dict(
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
