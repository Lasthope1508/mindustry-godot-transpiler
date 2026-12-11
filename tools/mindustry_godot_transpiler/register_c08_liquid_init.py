"""Liquid.init() register (N2688, bundled).

Liquid.init() is one of the six bundled SectorPreset
initialize/init + Liquid/StatusEffect init methods
of N2688 (batch C8-42, C8-33 SLOT-B4, Tier B,
MIRROR).
Frame (draft C8-33 SLOT-B4): the gas flag, boilPoint, color, gasColor and barColor (null when unset); the super leg is the empty Content.init, not ported.

NOT a twin-register: java_method `Liquid.init()` is 0-hit in
the ledger and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (main-thread FREE-check plus
body-literal check at HEAD b18c9aa9; only the generic
public void init decl is shared with other classes, and
the decl+body pair decides). One slice source for the
method itself: core/src/mindustry/type/Liquid.java.

Bundled-slice note: this script registers ONLY
Liquid.init(). The other five methods of N2688 (SectorPreset.initialize(Planet, int), SectorPreset.initialize(Planet, int, boolean), SectorPreset.removeContent(), SectorPreset.init(), Liquid.init(), StatusEffect.init())
have their own register scripts and merge into the SAME
N2688 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in draft order. MIRROR:
java_source is under /type/ for the bundle, so after all
six register scripts run, the merged contract keyed by
the "; "-joined godot_owner is created manually
(upsert_source_api_contract + shard rebuild, slices
shard before contracts shard) -- it does not
auto-generate from this script.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/Liquid.java'
JAVA_CLASS = 'mindustry.type.Liquid'
PROOF = '/root/C08LiquidInitProof'
OWNER = 'SourceContentRegistryRuntimeState.source_liquid_init_state'
PREFIX = 'source_liquid_init'
TESTS = ['test_c08_liquid_init_registration', 'test_all_c08_liquid_init_input_evidence_is_exact', 'test_liquid_init_state', 'test_reference_graph_and_actual_c08_liquid_init']
SLICE_SOURCES = ['core/src/mindustry/type/Liquid.java']
EXACT_EXPRS = ['    public void init(){', '        super.init();', '        if(gas){', '            boilPoint = -1;', '            color = color.cpy();', '            color.a = 0.6f;', '            gasColor = color;', '            if(barColor == null){', '                barColor = color.cpy().a(1f);', 'public class Liquid extends UnlockableContent implements Senseable{']
JAVA_METHOD = 'Liquid.init()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Liquid.init() Windows Godot proof -- debt in GOAL.md section 5: the N2688 proof runs headless on Linux here and waits for a Windows Godot run.', 'Liquid.init() is CLEAN, verified at HEAD b18c9aa9: java_method `Liquid.init()` is 0-hit in the ledger, the distinctive decl/body lines are 0-hit in ledger exact_exprs (only the generic public void init decl is shared with other classes -- decl+body pair decides), and the registry has 0 `source_liquid_init` symbols before this slice. No twin-register needed.', 'Frame (C8-33 SLOT-B4): the gas flag, boilPoint, color, gasColor and barColor (null when unset); the super leg is the empty Content.init, not ported. VOID in Java; GD returns the new state in the Dictionary envelope and never mutates frame inputs.', 'TRAP (gas identity): for gases color is copied, alpha set to 0.6, and gasColor becomes that same object (identity flag true); barColor defaults to an alpha-1 copy only when null. Non-gases pass through untouched.', 'The other five methods of the N2688 bundle (SectorPreset.initialize(Planet, int), SectorPreset.initialize(Planet, int, boolean), SectorPreset.removeContent(), SectorPreset.init(), Liquid.init(), StatusEffect.init()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Liquid.init().', 'Fifth of the six N2688 bundled methods; GD placement after source_sector_preset_init_state and before source_status_effect_init_state in the content registry home.', 'MIRROR bundle (java_source under /type/): the merged contract keyed by the "; "-joined godot_owner is created manually after all six register scripts run (upsert_source_api_contract + shard rebuild, slices shard before contracts shard); the individual contracts stay canonical-only.']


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
        'gas': a('bool', '        if(gas){', 'Whether the liquid is a gas.'),
        'boil_point': a('float', '            boilPoint = -1;', 'The boilPoint field before init.'),
        'color': a('Color', '            color = color.cpy();', 'The liquid color before init.'),
        'gas_color': a('Color', '            gasColor = color;', 'The gasColor field before init.'),
        'bar_color': a('Variant', '            if(barColor == null){', 'The barColor field, null when unset.'),
    }
    method_outputs = {
        'boil_point': a('float', '            boilPoint = -1;', 'Minus one for gases, unchanged otherwise.'),
        'color': a('Color', '            color.a = 0.6f;', 'The copied alpha-0.6 color for gases, unchanged otherwise.'),
        'gas_color': a('Color', '            gasColor = color;', 'The color itself for gases, unchanged otherwise.'),
        'bar_color': a('Variant', '                barColor = color.cpy().a(1f);', 'Alpha-1 copy when gas and unset, else as given.'),
        'gas_color_is_color': a('bool', '            gasColor = color;', 'Whether gasColor is the same object as color.'),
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
        ('N2688', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2688', {})
    source_symbols.upsert_source_slice(GODOT, 'N2688', dict(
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
