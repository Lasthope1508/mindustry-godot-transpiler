"""SectorPreset.initialize(Planet, int, boolean) register (N2688, bundled).

SectorPreset.initialize(Planet, int, boolean) is one of the six bundled SectorPreset
initialize/init + Liquid/StatusEffect init methods
of N2688 (batch C8-42, C8-33 SLOT-B4, Tier B,
MIRROR).
Frame (draft C8-33 SLOT-B4): the preset name, fileName (null when unset), generator presence, the planet descriptor, the sector index, the override flag, the precomputed data_presets map-or-null (planet.getData() result only, F2 call-line) and the planet sector count.

NOT a twin-register: java_method `SectorPreset.initialize(Planet, int, boolean)` is 0-hit in
the ledger and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (main-thread FREE-check plus
body-literal check at HEAD b18c9aa9; only the generic
public void init decl is shared with other classes, and
the decl+body pair decides). One slice source for the
method itself: core/src/mindustry/type/SectorPreset.java.

Bundled-slice note: this script registers ONLY
SectorPreset.initialize(Planet, int, boolean). The other five methods of N2688 (SectorPreset.initialize(Planet, int), SectorPreset.initialize(Planet, int, boolean), SectorPreset.removeContent(), SectorPreset.init(), Liquid.init(), StatusEffect.init())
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
JAVA_FILE = 'core/src/mindustry/type/SectorPreset.java'
JAVA_CLASS = 'mindustry.type.SectorPreset'
PROOF = '/root/C08SectorPresetInitializeOverrideProof'
OWNER = 'SourceContentRegistryRuntimeState.source_sector_preset_initialize_override_state'
PREFIX = 'source_sector_preset_initialize_override'
TESTS = ['test_c08_sector_preset_initialize_override_registration', 'test_all_c08_sector_preset_initialize_override_input_evidence_is_exact', 'test_sector_preset_initialize_override_state', 'test_reference_graph_and_actual_c08_sector_preset_initialize_override']
SLICE_SOURCES = ['core/src/mindustry/type/SectorPreset.java']
EXACT_EXPRS = ['    public void initialize(Planet planet, int sector, boolean override){', '        this.planet = planet;', '        if(generator == null){', '            this.generator = new FileMapGenerator(fileName == null ? this.name : fileName, this);', '        this.originalPosition = sector;', '        if(!override){', '            var data = planet.getData();', '            if(data != null){', '                sector = data.presets.get(name, sector);', '        sector %= planet.sectors.size;', '        this.sector = planet.sectors.get(sector == -1 ? 0 : sector);', '        if(sector != -1){', '            planet.preset(sector, this);', '            Log.warn("Preset \'@\' doesn\'t have a sector assigned.", name);', 'public class SectorPreset extends UnlockableContent{']
JAVA_METHOD = 'SectorPreset.initialize(Planet, int, boolean)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['SectorPreset.initialize(Planet, int, boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2688 proof runs headless on Linux here and waits for a Windows Godot run.', 'SectorPreset.initialize(Planet, int, boolean) is CLEAN, verified at HEAD b18c9aa9: java_method `SectorPreset.initialize(Planet, int, boolean)` is 0-hit in the ledger, the distinctive decl/body lines are 0-hit in ledger exact_exprs (only the generic public void init decl is shared with other classes -- decl+body pair decides), and the registry has 0 `source_sector_preset_initialize_override` symbols before this slice. No twin-register needed.', 'Frame (C8-33 SLOT-B4): the preset name, fileName (null when unset), generator presence, the planet descriptor, the sector index, the override flag, the precomputed data_presets map-or-null (planet.getData() result only, F2 call-line) and the planet sector count. VOID in Java; GD returns the new state in the Dictionary envelope and never mutates frame inputs.', 'TRAP (Java modulo): sector %= size keeps the dividend sign, so -1 stays -1 and -11 %% 10 is -1; the assigned sector is then index 0 but planet.preset is NOT called and the warning fires. TRAP (originalPosition): stored before the data remap. TRAP (override): override true skips the remap entirely.', 'The other five methods of the N2688 bundle (SectorPreset.initialize(Planet, int), SectorPreset.initialize(Planet, int, boolean), SectorPreset.removeContent(), SectorPreset.init(), Liquid.init(), StatusEffect.init()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY SectorPreset.initialize(Planet, int, boolean).', 'Second of the six N2688 bundled methods; GD placement after source_sector_preset_initialize_state and before source_sector_preset_remove_content_state in the content registry home.', 'MIRROR bundle (java_source under /type/): the merged contract keyed by the "; "-joined godot_owner is created manually after all six register scripts run (upsert_source_api_contract + shard rebuild, slices shard before contracts shard); the individual contracts stay canonical-only.']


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
        'name': a('String', '            this.generator = new FileMapGenerator(fileName == null ? this.name : fileName, this);', 'The preset name, generator fallback and remap key.'),
        'file_name': a('Variant', '            this.generator = new FileMapGenerator(fileName == null ? this.name : fileName, this);', 'The fileName field, null when unset.'),
        'generator_present': a('bool', '        if(generator == null){', 'Whether generator is already set.'),
        'planet': a('Variant', '        this.planet = planet;', 'The planet descriptor.'),
        'sector': a('int', '    public void initialize(Planet planet, int sector, boolean override){', 'The sector index argument.'),
        'override': a('bool', '        if(!override){', 'Whether the data remap is skipped.'),
        'data_presets': a('Variant', '                sector = data.presets.get(name, sector);', 'The precomputed planet data presets map, or null.'),
        'sectors_size': a('int', '        sector %= planet.sectors.size;', 'The planet sector count.'),
    }
    method_outputs = {
        'planet': a('Variant', '        this.planet = planet;', 'The planet descriptor stored on the preset.'),
        'generator_created': a('bool', '        if(generator == null){', 'Whether a FileMapGenerator was created.'),
        'generator_file_name': a('Variant', '            this.generator = new FileMapGenerator(fileName == null ? this.name : fileName, this);', 'The generator file name when created, else null.'),
        'original_position': a('int', '        this.originalPosition = sector;', 'The sector argument before any remap.'),
        'sector_index': a('int', '        sector %= planet.sectors.size;', 'The resolved sector index after remap and Java modulo.'),
        'assigned_sector_index': a('int', '        this.sector = planet.sectors.get(sector == -1 ? 0 : sector);', 'The index of the assigned sector object, 0 when unresolved.'),
        'preset_called': a('bool', '        if(sector != -1){', 'Whether planet.preset was called.'),
        'preset_sector_index': a('Variant', '            planet.preset(sector, this);', 'The preset call index, or null.'),
        'warn_message': a('Variant', '            Log.warn("Preset \'@\' doesn\'t have a sector assigned.", name);', 'The unassigned-sector warning, or null.'),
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
