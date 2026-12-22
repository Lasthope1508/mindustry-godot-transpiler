"""Blocks.load() (N2886, C8-43 SLOT-C1, canonical-only), last slice of draft C8-43 and of the approved VM pool.

Frame: assign-list descriptor confirmed by main thread at numbering N2886 per N2843 content-load and N2847 UnitTypes.load precedent; 425 assignments (417 string-named + 8 OreBlock item-arg, content name ore-<item>) across 17 regions in exact Java order as descriptor values, plus 5 unassigned legacy constructions and the ConstructBlock loop leg (sizes 1..Vars.maxBlockSize, after the first 5 assignments) pinned separately; anonymous subclass bodies descriptor-result only, no per-block properties ported; no F1-F6, no twin-register.
Only the frame is claimed: decl + 17 region markers + first assignment line of each region + ConstructBlock loop lines (37 exact lines); the 6,798-line initializer bodies stay deferred to the per-block-family slices that already own 816 of their lines.
FREE-check 6 steps at HEAD 4ceba3ac (2026-12-22): java_method exact + prefix Blocks.load( + shorthand/bare 0-hit (call-site Blocks.load(); is dependency evidence in an earlier createBaseContent slice, not claimed), distinctive frame lines 0-hit in ledger exact_exprs (generic decl shared, decl+body pair decides, not twin), registry stem source_blocks_load 0-hit, planned files absent, GD symbol absent, N2886 free, ledger 2349 / registry 23380 before slice. No twin, no shorthand-credit.
Canonical-only: java_source content/ has no /type/, mirror JSONs untouched.
GD home per draft: SourceContentRegistryRuntimeState.gd, appended after TeamEntries.load.
"""

import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/content/Blocks.java'
PROOF = '/root/C08BlocksLoadProof'
OWNER = 'SourceContentRegistryRuntimeState.source_blocks_load_state'
PREFIX = 'source_blocks_load_state'
TESTS = ['test_c08_blocks_load_registration', 'test_all_c08_blocks_load_input_evidence_is_exact', 'test_blocks_load_state', 'test_reference_graph_and_actual_c08_blocks_load']
SLICE_SOURCES = ['core/src/mindustry/content/Blocks.java']
EXACT_EXPRS = ['    public static void load(){', '        //region environment', '        air = new AirBlock("air");', '        //region ore', '        oreCopper = new OreBlock(Items.copper){{', '        //region crafting', '        graphitePress = new GenericCrafter("graphite-press"){{', '        //region defense', '        copperWall = new Wall("copper-wall"){{', '        //region distribution', '        conveyor = new Conveyor("conveyor"){{', '        //region liquid', '        mechanicalPump = new Pump("mechanical-pump"){{', '        //region power', '        powerNode = new PowerNode("power-node"){{', '        //region production', '        mechanicalDrill = new Drill("mechanical-drill"){{', '        //region storage', '        coreShard = new CoreBlock("core-shard"){{', '        //region turrets', '        duo = new ItemTurret("duo"){{', '        //region units', '        groundFactory = new UnitFactory("ground-factory"){{', '        //region units - erekir', '        tankFabricator = new UnitFactory("tank-fabricator"){{', '        //region payloads', '        payloadConveyor = new PayloadConveyor("payload-conveyor"){{', '        //region sandbox', '        powerSource = new PowerSource("power-source"){{', '        //region legacy', '        new LegacyMechPad("legacy-mech-pad");', '        //region campaign', '        launchPad = new LaunchPad("launch-pad"){{', '        //region logic', '        message = new MessageBlock("message"){{', '        for(int i = 1; i <= Vars.maxBlockSize; i++){', '            new ConstructBlock(i);']
JAVA_METHOD = 'Blocks.load()'
JAVA_CLASS = 'mindustry.content.Blocks'
DEFERRED = ['Blocks.load() Windows Godot proof -- debt in GOAL.md section 5: the N2886 proof runs headless on Linux here and waits for a Windows Godot run.', 'Blocks.load() FREE-check 6 steps at HEAD 4ceba3ac (2026-12-22): java_method exact + prefix Blocks.load( + shorthand/bare 0-hit, distinctive frame lines 0-hit in ledger exact_exprs (generic decl shared, decl+body pair decides, not a twin), registry stem source_blocks_load 0-hit, planned files absent, GD symbol absent, N2886 free, ledger 2349 / registry 23380 before slice. No twin, no shorthand-credit.', 'Dependency evidence not re-claimed: call-site Blocks.load(); owned by an earlier createBaseContent slice.', 'Frame: assign-list descriptor confirmed by main thread at numbering N2886 per N2843 content-load and N2847 UnitTypes.load precedent; 425 assignments in exact Java order with field/content-name/type/region descriptor values, 5 unassigned legacy constructions and the ConstructBlock loop leg pinned separately, anonymous subclass bodies descriptor-result only, no per-block properties ported; no F1-F6, no twin-register.', 'Only the frame is claimed (decl + 17 region markers + first assignment per region + ConstructBlock loop, 37 exact lines); the 6,798-line initializer bodies are deferred to per-block-family slices, 816 of their non-empty lines already exact_expr elsewhere, not re-claimed here.', 'Canonical-only: java_source content/ has no /type/, mirror JSONs untouched.', 'Blocks.load() live side effects are descriptor values only; a throw at an assignment leg appends that leg then skips every later leg, completed counts legs before it; ConstructBlock sizes appear only once leg 5 is reached, legacy constructions only once leg 404 is reached.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'throw_at': a('int', '    public static void load(){', 'Source-backed Blocks.load() input throw_at.'),
        'error': a('Object', '    public static void load(){', 'Source-backed Blocks.load() input error.'),
        'max_block_size': a('int', '        for(int i = 1; i <= Vars.maxBlockSize; i++){', 'Source-backed Blocks.load() input max_block_size.')
    }
    method_outputs = {
        'assignments': a('Seq', '        air = new AirBlock("air");', 'Source-backed Blocks.load() output assignments.'),
        'content_names': a('Seq', '        message = new MessageBlock("message"){{', 'Source-backed Blocks.load() output content_names.'),
        'types': a('Seq', '        duo = new ItemTurret("duo"){{', 'Source-backed Blocks.load() output types.'),
        'regions': a('Seq', '        //region environment', 'Source-backed Blocks.load() output regions.'),
        'construct_blocks': a('Seq', '            new ConstructBlock(i);', 'Source-backed Blocks.load() output construct_blocks.'),
        'legacy': a('Seq', '        new LegacyMechPad("legacy-mech-pad");', 'Source-backed Blocks.load() output legacy.'),
        'throws': a('boolean', '    public static void load(){', 'Source-backed Blocks.load() output throws.'),
        'error': a('Object', '    public static void load(){', 'Source-backed Blocks.load() output error.'),
        'completed': a('int', '    public static void load(){', 'Source-backed Blocks.load() output completed.')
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
    entries = [('N2886', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2886', {})
    source_symbols.upsert_source_slice(GODOT, 'N2886', dict(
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
