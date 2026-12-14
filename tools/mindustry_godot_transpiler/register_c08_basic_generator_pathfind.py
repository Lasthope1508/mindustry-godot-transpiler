"""BasicGenerator.pathfind(int, int, int, int, TileHeuristic, DistanceHeuristic) (N2767, bundled).

BasicGenerator.pathfind(int, int, int, int, TileHeuristic, DistanceHeuristic) is one of the six Generator small
methods of N2767 (research C8-37 SLOT-B10,
Tier B, canonical-only -- maps/generators/ has
no /type/, nothing mirrors into the type JSONs).

Frame: Astar.pathfind delegate descriptor; GD computes the darkness <= 1 passable predicate over tile descriptors, heuristics and the Astar result pass through by identity.

GD home: stem convention -- generator stems in
SourcePlanetGeneratorState.gd; inserted in Java
order around existing siblings. Canonical-only,
no mirror.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD eca04709 (2026-12-14) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
forms too), the decl+body pair 0-hit in every
slice's exact_exprs, the registry has 0
`source_basic_generator_pathfind_state` symbols, planned files
absent, and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
BasicGenerator.pathfind(int, int, int, int, TileHeuristic, DistanceHeuristic). The other five methods of the
bundle have their own register scripts and merge
into the SAME N2767 ledger entry (combined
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
JAVA_FILE = 'core/src/mindustry/maps/generators/BasicGenerator.java'
PROOF = '/root/C08BasicGeneratorPathfindProof'
OWNER = 'SourcePlanetGeneratorState.source_basic_generator_pathfind_state'
TESTS = ['test_c08_basic_generator_pathfind_registration', 'test_all_c08_basic_generator_pathfind_input_evidence_is_exact', 'test_basic_generator_pathfind_state', 'test_reference_graph_and_actual_c08_basic_generator_pathfind']
SLICE_SOURCES = [
    'core/src/mindustry/maps/generators/BasicGenerator.java',
]
EXACT_EXPRS = ['    public Seq<Tile> pathfind(int startX, int startY, int endX, int endY, TileHeuristic th, DistanceHeuristic dh){', '        return Astar.pathfind(startX, startY, endX, endY, th, dh, tile -> world.getDarkness(tile.x, tile.y) <= 1f);']
JAVA_METHOD = 'BasicGenerator.pathfind(int, int, int, int, TileHeuristic, DistanceHeuristic)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['BasicGenerator.pathfind(int, int, int, int, TileHeuristic, DistanceHeuristic) Windows Godot proof -- debt in GOAL.md section 5: the N2767 proof runs headless on Linux here and waits for a Windows Godot run.', 'BasicGenerator.pathfind(int, int, int, int, TileHeuristic, DistanceHeuristic) is CLEAN, verified FREE-check 6 steps at HEAD eca04709 (2026-12-14): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand forms too), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_basic_generator_pathfind_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: Astar.pathfind delegate descriptor; GD computes the darkness <= 1 passable predicate over tile descriptors, heuristics and the Astar result pass through by identity. (research C8-37 SLOT-B10)', 'Canonical-only slice: maps/generators/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2761-N2765 precedent).', "Bundled-slice note: this script registers ONLY BasicGenerator.pathfind(int, int, int, int, TileHeuristic, DistanceHeuristic). The other five methods of the N2767 bundle (BaseGenerator.getDifficultyWall(int, float), BaseGenerator.postGenerate(), BaseGenerator.tryPlace(BasePart, int, int, Team, Rand), BasicGenerator.tech(), BasicGenerator.pathfind(int, int, int, int, TileHeuristic, DistanceHeuristic), PlanetGenerator.onSectorCaptured(Sector)) have their own register scripts and merge into the SAME N2767 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- generator stems in SourcePlanetGeneratorState.gd; functions inserted in Java order around existing siblings (onSectorCaptured 34 before beforeSaveWrite 42, tech 218 between cliffs 155 and each 274, pathfind 447 between erase and trimDark 451, getDifficultyWall 33 and postGenerate 174 before BaseGenerator.pass 189, tryPlace 198 between pass 189 and set 275). Canonical-only: maps/generators/ has no /type/, no mirror.']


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
        'start_x': a('int', '    public Seq<Tile> pathfind(int startX, int startY, int endX, int endY, TileHeuristic th, DistanceHeuristic dh){', 'Start x.'),
        'start_y': a('int', '    public Seq<Tile> pathfind(int startX, int startY, int endX, int endY, TileHeuristic th, DistanceHeuristic dh){', 'Start y.'),
        'end_x': a('int', '    public Seq<Tile> pathfind(int startX, int startY, int endX, int endY, TileHeuristic th, DistanceHeuristic dh){', 'End x.'),
        'end_y': a('int', '    public Seq<Tile> pathfind(int startX, int startY, int endX, int endY, TileHeuristic th, DistanceHeuristic dh){', 'End y.'),
        'tile_heuristic': a('Variant', '    public Seq<Tile> pathfind(int startX, int startY, int endX, int endY, TileHeuristic th, DistanceHeuristic dh){', 'TileHeuristic identity.'),
        'distance_heuristic': a('Variant', '    public Seq<Tile> pathfind(int startX, int startY, int endX, int endY, TileHeuristic th, DistanceHeuristic dh){', 'DistanceHeuristic identity.'),
        'tiles': a('Array', '        return Astar.pathfind(startX, startY, endX, endY, th, dh, tile -> world.getDarkness(tile.x, tile.y) <= 1f);', 'Tile descriptors with precomputed darkness.'),
        'astar_result': a('Variant', '        return Astar.pathfind(startX, startY, endX, endY, th, dh, tile -> world.getDarkness(tile.x, tile.y) <= 1f);', 'Precomputed Astar.pathfind result.')
    }
    method_outputs = {
        'ops': a('Array', '        return Astar.pathfind(startX, startY, endX, endY, th, dh, tile -> world.getDarkness(tile.x, tile.y) <= 1f);', 'Single astar_pathfind delegate op.'),
        'path': a('Variant', '        return Astar.pathfind(startX, startY, endX, endY, th, dh, tile -> world.getDarkness(tile.x, tile.y) <= 1f);', 'Astar result identity.'),
        'passable': a('Array', '        return Astar.pathfind(startX, startY, endX, endY, th, dh, tile -> world.getDarkness(tile.x, tile.y) <= 1f);', 'darkness <= 1 flag per tile.')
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
        ('N2767', OWNER, 'source_basic_generator_pathfind_state', JAVA_FILE, 'mindustry.maps.generators.BasicGenerator', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed BasicGenerator.pathfind(int, int, int, int, TileHeuristic, DistanceHeuristic) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed BasicGenerator.pathfind(int, int, int, int, TileHeuristic, DistanceHeuristic) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2767', {})
    source_symbols.upsert_source_slice(GODOT, 'N2767', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.generators.BasicGenerator'),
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
