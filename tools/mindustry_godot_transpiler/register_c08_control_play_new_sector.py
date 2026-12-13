"""Control.playNewSector(Sector, Sector, WorldReloader) register (N2737, bundled).

Control.playNewSector(Sector, Sector, WorldReloader) is one of the eleven bundled Control/World/Schematic delegate methods of N2737 (batch C8-52, C8-36 SLOT-A4, Tier A, canonical-only).
Frame (draft C8-36 SLOT-A4): origin/sector/reloader are opaque descriptors passed by identity; the five-arg callee descriptor carries fresh-params and null beforePlay legs.

NOT a twin-register: java_method `Control.playNewSector(Sector, Sector, WorldReloader)` is 0-hit in
the ledger (exact, shorthand, raw-type and inner-class forms) and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (FREE-check at HEAD 4efc3445). One slice source
for the method itself: core/src/mindustry/core/Control.java.

Bundled-slice note: this script registers ONLY
Control.playNewSector(Sector, Sector, WorldReloader). The other ten methods of N2737 (Control.playMap(Map, Rules); Control.playSector(Sector); Control.playSector(Sector, Sector); World.beginMapLoad(); World.Context.begin(); World.Context.end(); World.Context.resize(int, int); World.Context.tile(int); World.FilterContext.end(); Schematic.save())
have their own register scripts and merge into the SAME
N2737 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in draft order. Canonical-only:
no /type/ owner in the bundle, so no mirror contract.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Control.java'
JAVA_CLASS = 'mindustry.core.Control'
PROOF = '/root/C08ControlPlayNewSectorProof'
OWNER = 'SourceGameHeadlessState.source_control_play_new_sector_state'
PREFIX = 'source_control_play_new_sector'
TESTS = ['test_c08_control_play_new_sector_registration', 'test_all_c08_control_play_new_sector_input_evidence_is_exact', 'test_control_play_new_sector_state', 'test_reference_graph_and_actual_c08_control_play_new_sector']
SLICE_SOURCES = ['core/src/mindustry/core/Control.java']
EXACT_EXPRS = ['    public void playNewSector(@Nullable Sector origin, Sector sector, WorldReloader reloader){', '        playNewSector(origin, sector, reloader, new WorldParams(), null);']
JAVA_METHOD = 'Control.playNewSector(Sector, Sector, WorldReloader)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Control.playNewSector(Sector, Sector, WorldReloader) Windows Godot proof -- debt in GOAL.md section 5: the N2737 proof runs headless on Linux here and waits for a Windows Godot run.', 'Control.playNewSector(Sector, Sector, WorldReloader) is CLEAN, verified at HEAD 4efc3445: java_method `Control.playNewSector(Sector, Sector, WorldReloader)` is 0-hit in the ledger (exact, shorthand, raw-type and inner-class forms), the distinctive decl/body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_control_play_new_sector` symbols before this slice. No twin-register needed.', 'Frame (C8-36 SLOT-A4): origin/sector/reloader are opaque descriptors passed by identity; the five-arg callee descriptor carries fresh-params and null beforePlay legs. GD returns the result in the Dictionary envelope and never mutates frame inputs.', 'TRAP (hardcoded null): beforePlay is always null from this overload; GD never invents a runnable.', 'The other ten methods of the N2737 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Control.playNewSector(Sector, Sector, WorldReloader).', 'Canonical-only: the bundle java_source contains no /type/ owner, so no mirror contract is created for N2737.']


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
        'planet_name': a('String', '        Core.settings.putJson(name + "-campaign-rules", campaignRules);', 'The Planet name field the key is built from.'),
        'campaign_rules': a('Dictionary', '        Core.settings.putJson(name + "-campaign-rules", campaignRules);', 'The campaignRules object descriptor putJson serializes; GD passes it through by identity, never serializes.'),
    }
    method_outputs = {
        'settings_ops': a('Array', '        Core.settings.putJson(name + "-campaign-rules", campaignRules);', 'One put_json descriptor: name + "-campaign-rules" with the campaignRules descriptor.'),
    }
    return method_inputs, method_outputs


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'origin': a('Variant', '    public void playNewSector(@Nullable Sector origin, Sector sector, WorldReloader reloader){', 'The nullable origin Sector descriptor; GD passes it through by identity.'),
        'sector': a('Variant', '    public void playNewSector(@Nullable Sector origin, Sector sector, WorldReloader reloader){', 'The Sector descriptor; GD passes it through by identity.'),
        'reloader': a('Variant', '    public void playNewSector(@Nullable Sector origin, Sector sector, WorldReloader reloader){', 'The WorldReloader descriptor; GD passes it through by identity.')
    }
    method_outputs = {
        'delegate': a('String', '        playNewSector(origin, sector, reloader, new WorldParams(), null);', 'The five-arg playNewSector callee descriptor; its body is not ported here.'),
        'origin': a('Variant', '        playNewSector(origin, sector, reloader, new WorldParams(), null);', 'The origin argument, identity preserved.'),
        'sector': a('Variant', '        playNewSector(origin, sector, reloader, new WorldParams(), null);', 'The sector argument, identity preserved.'),
        'reloader': a('Variant', '        playNewSector(origin, sector, reloader, new WorldParams(), null);', 'The reloader argument, identity preserved.'),
        'params_new': a('bool', '        playNewSector(origin, sector, reloader, new WorldParams(), null);', 'A fresh WorldParams is constructed per call.'),
        'before_play': a('Variant', '        playNewSector(origin, sector, reloader, new WorldParams(), null);', 'The hardcoded null beforePlay runnable.')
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
        ('N2737', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2737', {})
    source_symbols.upsert_source_slice(GODOT, 'N2737', dict(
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
