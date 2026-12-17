"""Schematics.create(int, int, int, int) (N2826, bundled).

Schematics.create(int, int, int, int) is one of the six methods of
N2826 (research C8-40 SLOT-B9, Tier B,
canonical-only -- no /type/ source in this
bundle, nothing mirrors into the type JSONs).

Frame: stream/entity-descriptor confirmed by main thread at numbering N2826 (stream/entity precedent); rotated (F6) not ported, rotate delegates to rotated descriptor results; no F1-F6, no twin-register.

FREE-check 6 steps at HEAD 68b464b4 (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit (only overload siblings Schematics.read(Fi) N2825 / Schematics.write(Schematic, Fi) N2776), decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2826 free. No twin.

Bundled-slice note: the six N2826 methods (Schematics.create(int, int, int, int), Schematics.read(InputStream), Schematics.write(Schematic, OutputStream), Schematics.rotate(Schematic, int), SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>), SpawnGroup.createUnit(Team, int)) have their own register scripts merging into the SAME N2826 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.

GD home deviation: SpawnGroup methods live in SourceWaveSpawnRuntimeState.gd (existing SpawnGroup home, stem wins over draft SourceWavesState); Schematics methods in SourceSchematicState.gd, Java order around siblings. Canonical-only: no /type/ source, no mirror.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Schematics.java'
PROOF = '/root/C08SchematicsCreateProof'
OWNER = 'SourceSchematicState.source_schematics_create_state'
PREFIX = 'source_schematics_create_state'
TESTS = ['test_c08_schematics_create_registration', 'test_all_c08_schematics_create_input_evidence_is_exact', 'test_schematics_create_state', 'test_reference_graph_and_actual_c08_schematics_create']
SLICE_SOURCES = ['core/src/mindustry/game/Schematics.java']
EXACT_EXPRS = ['    public Schematic create(int x, int y, int x2, int y2){', '        Team team = headless ? null : Vars.player.team();', '        NormalizeResult result = Placement.normalizeArea(x, y, x2, y2, 0, false, maxSchematicSize);', '                if(linked != null && (!linked.isDiscovered(team) || !linked.wasVisible)) continue;', '                if(linked != null && realBlock != null && (realBlock.isVisible() || realBlock instanceof CoreBlock)){', '                    int bot = realBlock.size % 2 == 1 ? -realBlock.size/2 : -(realBlock.size - 1)/2;', '            return new Schematic(new Seq<>(), new StringMap(), 1, 1);', '        int width = x2 - x + 1, height = y2 - y + 1;', '                if(tile != null && !counted.contains(tile.pos()) && realBlock != null', '                    Object config = tile instanceof ConstructBuild cons ? cons.lastConfig : tile.config();', '                    tiles.add(new Stile(realBlock, tile.tileX() + offsetX, tile.tileY() + offsetY, config, (byte)tile.rotation));', '        return new Schematic(tiles, new StringMap(), width, height);']
JAVA_METHOD = 'Schematics.create(int, int, int, int)'
JAVA_CLASS = 'mindustry.game.Schematics'
DEFERRED = ['Schematics.create(int, int, int, int) Windows Godot proof -- debt in GOAL.md section 5: the N2826 proof runs headless on Linux here and waits for a Windows Godot run.', 'Schematics.create(int, int, int, int) FREE-check 6 steps at HEAD 68b464b4 (2026-12-17): java_method full-form + prefix + bare shorthand 0-hit (only overload siblings Schematics.read(Fi) N2825 / Schematics.write(Schematic, Fi) N2776), decl+body distinctive lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2826 free. No twin.', 'Frame (research C8-40 SLOT-B9): stream/entity-descriptor confirmed by main thread at numbering N2826 (stream/entity precedent); rotated (F6) not ported, rotate delegates to rotated descriptor results; no F1-F6, no twin-register.', "Bundled-slice note: the six N2826 methods (Schematics.create(int, int, int, int), Schematics.read(InputStream), Schematics.write(Schematic, OutputStream), Schematics.rotate(Schematic, int), SpawnGroup.createUnit(Team, float, float, float, int, Cons<Unit>), SpawnGroup.createUnit(Team, int)) have their own register scripts merging into the SAME N2826 ledger entry (combined fields joined with '; ', N1800/N2585 precedent); merge idempotent and order preserving.", 'GD home deviation: SpawnGroup methods live in SourceWaveSpawnRuntimeState.gd (existing SpawnGroup home, stem wins over draft SourceWavesState); Schematics methods in SourceSchematicState.gd, Java order around siblings. Canonical-only: no /type/ source, no mirror.', 'Schematics.create(int, int, int, int) live side effects are descriptor ops only; no live schematic/world/unit object is ported.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'x': a('int', '    public Schematic create(int x, int y, int x2, int y2){', 'Source-backed Schematics.create(int, int, int, int) input x.'),
        'y': a('int', '    public Schematic create(int x, int y, int x2, int y2){', 'Source-backed Schematics.create(int, int, int, int) input y.'),
        'x2': a('int', '    public Schematic create(int x, int y, int x2, int y2){', 'Source-backed Schematics.create(int, int, int, int) input x2.'),
        'y2': a('int', '    public Schematic create(int x, int y, int x2, int y2){', 'Source-backed Schematics.create(int, int, int, int) input y2.'),
        'headless': a('bool', '        Team team = headless ? null : Vars.player.team();', 'Source-backed Schematics.create(int, int, int, int) input headless.'),
        'player_team': a('Variant', '        Team team = headless ? null : Vars.player.team();', 'Source-backed Schematics.create(int, int, int, int) input player_team.'),
        'normalized': a('Dictionary', '        NormalizeResult result = Placement.normalizeArea(x, y, x2, y2, 0, false, maxSchematicSize);', 'Source-backed Schematics.create(int, int, int, int) input normalized.'),
        'max_schematic_size': a('int', '        NormalizeResult result = Placement.normalizeArea(x, y, x2, y2, 0, false, maxSchematicSize);', 'Source-backed Schematics.create(int, int, int, int) input max_schematic_size.'),
        'cells': a('Array', '                Building linked = world.build(cx, cy);', 'Source-backed Schematics.create(int, int, int, int) input cells.'),
    }
    method_outputs = {
        'schematic': a('Dictionary', '        return new Schematic(tiles, new StringMap(), width, height);', 'Source-backed Schematics.create(int, int, int, int) output schematic.'),
        'ops': a('Array', '        NormalizeResult result = Placement.normalizeArea(x, y, x2, y2, 0, false, maxSchematicSize);', 'Source-backed Schematics.create(int, int, int, int) output ops.'),
        'found': a('bool', '        boolean found = false;', 'Source-backed Schematics.create(int, int, int, int) output found.'),
        'team': a('Variant', '        Team team = headless ? null : Vars.player.team();', 'Source-backed Schematics.create(int, int, int, int) output team.'),
        'bounds': a('Array', '        int minx = x2, miny = y2, maxx = x, maxy = y;', 'Source-backed Schematics.create(int, int, int, int) output bounds.'),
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
    entries = [('N2826', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2826', {})
    source_symbols.upsert_source_slice(GODOT, 'N2826', dict(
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
