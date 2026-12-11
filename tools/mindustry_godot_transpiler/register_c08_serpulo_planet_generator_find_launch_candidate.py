"""SerpuloPlanetGenerator.findLaunchCandidate(Sector, Sector) register (N2710, bundled).

SerpuloPlanetGenerator.findLaunchCandidate(Sector, Sector) is one of the two bundled findLaunchCandidate methods of N2710 (batch C8-46, C8-34 SLOT-C2, Tier C, canonical-only).
Frame (draft C8-34 SLOT-C2): same descriptor frame as the PlanetGenerator sibling. Numbered destinations (no preset or no requireUnlock) launch only from an allowNumberedLaunch sector -- the N2645 sibling GD model is called, its body is not re-derived; selected counts when near (near_ids membership), else the first near sector passing (Seq.find order). A requireUnlock preset delegates to the super model in this same slice.

NOT a twin-register: java_method `SerpuloPlanetGenerator.findLaunchCandidate(Sector, Sector)` is 0-hit in the ledger and the distinctive body lines are 0-hit in ledger exact_exprs (main-thread FREE-check plus body-literal check at HEAD 7629c8d8); the decl line is shared with the PlanetGenerator override in this same bundle, which is decl-share inside one slice, not a twin. One slice source for the method itself: core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java.

Bundled-slice note: this script registers ONLY SerpuloPlanetGenerator.findLaunchCandidate(Sector, Sector). The other method of N2710 (PlanetGenerator.findLaunchCandidate(Sector, Sector)) has its own register script and merges into the SAME N2710 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. Canonical-only: java_source has no /type/, so no type mirror contract.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java'
JAVA_CLASS = 'mindustry.maps.planet.SerpuloPlanetGenerator'
PROOF = '/root/C08SerpuloPlanetGeneratorFindLaunchCandidateProof'
OWNER = 'SourcePlanetGeneratorState.source_serpulo_planet_generator_find_launch_candidate_state'
PREFIX = 'source_serpulo_planet_generator_find_launch_candidate'
TESTS = ['test_c08_serpulo_planet_generator_find_launch_candidate_registration', 'test_all_c08_serpulo_planet_generator_find_launch_candidate_input_evidence_is_exact', 'test_serpulo_planet_generator_find_launch_candidate_state', 'test_reference_graph_and_actual_c08_serpulo_planet_generator_find_launch_candidate']
SLICE_SOURCES = ['core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java']
EXACT_EXPRS = ['    public @Nullable Sector findLaunchCandidate(Sector destination, @Nullable Sector selected){', '        if(destination.preset == null || !destination.preset.requireUnlock){', '            if(selected != null && selected.isNear(destination) && allowNumberedLaunch(selected)){', '                return destination.near().find(this::allowNumberedLaunch);', '            return super.findLaunchCandidate(destination, selected);']
JAVA_METHOD = 'SerpuloPlanetGenerator.findLaunchCandidate(Sector, Sector)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['SerpuloPlanetGenerator.findLaunchCandidate(Sector, Sector) Windows Godot proof -- debt in GOAL.md section 5: the N2710 proof runs headless on Linux here and waits for a Windows Godot run.', 'SerpuloPlanetGenerator.findLaunchCandidate(Sector, Sector) is CLEAN, verified at HEAD 7629c8d8: java_method is 0-hit in the ledger (whitespace-normalized), the distinctive body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_serpulo_planet_generator_find_launch_candidate` symbols before this slice. No twin-register needed; the shared decl line with the PlanetGenerator sibling is decl-share inside this bundle.', 'Frame (C8-34 SLOT-C2): allowNumberedLaunch via the N2645 sibling GD model (called, body not quoted); Seq.find first-match order; requireUnlock delegates to the super model in this slice; GD returns the nullable result in the Dictionary envelope and never mutates frame inputs.', 'The other method of the N2710 bundle (PlanetGenerator.findLaunchCandidate(Sector, Sector)) is a separate GD function in the same slice with its own register script -- this script ports ONLY SerpuloPlanetGenerator.findLaunchCandidate(Sector, Sector).', 'Canonical-only bundle: java_source maps/generators + maps/planet (no /type/), so no type mirror contract is created for N2710.']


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
        'destination': a('Dictionary', '        if(destination.preset == null || !destination.preset.requireUnlock){', 'Destination descriptor {id, planet, preset_present, require_unlock, allow_launch_loadout, near_ids}.'),
        'selected': a('Dictionary', '            if(selected != null && selected.isNear(destination) && allowNumberedLaunch(selected)){', 'Selected sector descriptor with present flag and allowNumberedLaunch inputs; present=false models null.'),
        'sectors': a('Array', '                return destination.near().find(this::allowNumberedLaunch);', 'destination.planet.sectors descriptors in Java order; near sectors resolved by near_ids.'),
        'loadout': a('Array', '            return super.findLaunchCandidate(destination, selected);', 'Precomputed rules.loadout stacks forwarded to the super model on the requireUnlock branch.'),
    }
    method_outputs = {
        'has_launch_sector': a('bool', '                return destination.near().find(this::allowNumberedLaunch);', 'True when a launch sector was found; false models the Java null return.'),
        'launch_sector_id': a('int', '            return super.findLaunchCandidate(destination, selected);', 'Id of the chosen launch sector, -1 when null.'),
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
        ('N2710', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2710', {})
    source_symbols.upsert_source_slice(GODOT, 'N2710', dict(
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
