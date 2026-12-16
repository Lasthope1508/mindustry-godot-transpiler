"""BasicGenerator.oreAround(Block, Block, int, float, float) (N2804, bundled).

BasicGenerator.oreAround(Block, Block, int, float, float) is one of the six methods of N2804
(research C8-39 SLOT-B9, canonical-only --
maps/generators/ has no /type/, nothing mirrors
into the type JSONs).

MAIN THREAD XÁC NHẬN conditional noise/chance-value descriptor frame khi cấp số 2026-12-16 (noise-value precomputed, tiền lệ N2785-N2787) -- recorded here and in deferred.

Frame: noise-value descriptor; air+surface gate short-circuits noise, within(radius + 0.001) strict wall search, setOverlay on found.

GD home: stem convention -- SourcePlanetGeneratorState.gd
in Java order generate 32/oreAround 107/wallOre 131/
noise 198/tech 222/distort 244.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 55782720 (2026-12-16) verified the
java_method exact 0-hit in the ledger
(whitespace-normalized, `(` terminator; prefix hits
are other overloads generate() N2794 / tech() N2767),
the decl+body pair 0-hit in every slice's
exact_exprs, the registry has 0
`source_basic_generator_ore_around_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
BasicGenerator.oreAround(Block, Block, int, float, float). The other methods of the bundle have their
own register scripts and merge into the SAME
N2804 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/generators/BasicGenerator.java'
PROOF = '/root/C08BasicGeneratorOreAroundProof'
OWNER = 'SourcePlanetGeneratorState.source_basic_generator_ore_around_state'
TESTS = ['test_c08_basic_generator_ore_around_registration', 'test_all_c08_basic_generator_ore_around_input_evidence_is_exact', 'test_basic_generator_ore_around_state', 'test_reference_graph_and_actual_c08_basic_generator_ore_around']
SLICE_SOURCES = [
    'core/src/mindustry/maps/generators/BasicGenerator.java',
]
EXACT_EXPRS = ['    public void oreAround(Block ore, Block wall, int radius, float scl, float thresh){', '            if(tile.block() == Blocks.air && tile.floor().hasSurface() && noise(x, y + ore.id*999, scl, 1f) > thresh){', '                        if(Mathf.within(dx, dy, x, y, radius + 0.001f) && tiles.in(dx, dy) && tiles.get(dx, dy).block() == wall){', '                    tile.setOverlay(ore);']
JAVA_METHOD = 'BasicGenerator.oreAround(Block, Block, int, float, float)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['BasicGenerator.oreAround(Block, Block, int, float, float) Windows Godot proof -- debt in GOAL.md section 5: the N2804 proof runs headless on Linux here and waits for a Windows Godot run.', 'BasicGenerator.oreAround(Block, Block, int, float, float) is CLEAN, verified FREE-check 6 steps at HEAD 55782720 (2026-12-16): java_method exact 0-hit (whitespace-normalized, `(` terminator; prefix hits are other overloads generate() N2794 / tech() N2767), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_basic_generator_ore_around_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: noise-value descriptor; air+surface gate short-circuits noise, within(radius + 0.001) strict wall search, setOverlay on found. MAIN THREAD XÁC NHẬN conditional noise/chance-value descriptor frame khi cấp số 2026-12-16 (noise-value precomputed, tiền lệ N2785-N2787) -- recorded here and in deferred. (research C8-39 SLOT-B9)', 'Canonical-only slice: maps/generators/ has no /type/ segment, so nothing mirrors into the type JSONs.', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2804 bundle (BasicGenerator.generate(Tiles, WorldParams), BasicGenerator.oreAround(Block, Block, int, float, float), BasicGenerator.wallOre(Block, Block, float, float), BasicGenerator.noise(Block, Block, int, float, float, float), BasicGenerator.tech(Block, Block, Block), BasicGenerator.distort(float, float)) have their own register scripts and merge into the SAME N2804 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; '); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- SourcePlanetGeneratorState.gd in Java order generate 32/oreAround 107/wallOre 131/noise 198/tech 222/distort 244 (generate_tiles before generate_empty 40, ore_around+wall_ore after ore 96 before cliffs 155, noise_block after terrain 181 before overlay 210, tech_blocks+distort after tech() 218 before scatter 263). Canonical-only: no /type/, no mirror.']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'width': a('int', '    public void oreAround(Block ore, Block wall, int radius, float scl, float thresh){', 'Grid width descriptor.'),
        'height': a('int', '    public void oreAround(Block ore, Block wall, int radius, float scl, float thresh){', 'Grid height descriptor.'),
        'block': a('Array', '            if(tile.block() == Blocks.air && tile.floor().hasSurface() && noise(x, y + ore.id*999, scl, 1f) > thresh){', 'Per-tile block tokens, idx = y*width+x.'),
        'has_surface': a('Array', '            if(tile.block() == Blocks.air && tile.floor().hasSurface() && noise(x, y + ore.id*999, scl, 1f) > thresh){', 'Per-tile floor hasSurface flags.'),
        'overlay': a('Array', '                    tile.setOverlay(ore);', 'Per-tile overlay tokens before the pass.'),
        'ore': a('String', '                    tile.setOverlay(ore);', 'The ore overlay token.'),
        'ore_id': a('int', '            if(tile.block() == Blocks.air && tile.floor().hasSurface() && noise(x, y + ore.id*999, scl, 1f) > thresh){', 'ore.id feeding the noise y offset (precomputed noise).'),
        'wall': a('String', '                        if(Mathf.within(dx, dy, x, y, radius + 0.001f) && tiles.in(dx, dy) && tiles.get(dx, dy).block() == wall){', 'The wall block token searched around each tile.'),
        'air_block': a('String', '            if(tile.block() == Blocks.air && tile.floor().hasSurface() && noise(x, y + ore.id*999, scl, 1f) > thresh){', 'Blocks.air token.'),
        'radius': a('int', '                        if(Mathf.within(dx, dy, x, y, radius + 0.001f) && tiles.in(dx, dy) && tiles.get(dx, dy).block() == wall){', 'Search radius; within uses radius + 0.001 strict.'),
        'scl': a('float', '            if(tile.block() == Blocks.air && tile.floor().hasSurface() && noise(x, y + ore.id*999, scl, 1f) > thresh){', 'Noise scale (noise precomputed).'),
        'thresh': a('float', '            if(tile.block() == Blocks.air && tile.floor().hasSurface() && noise(x, y + ore.id*999, scl, 1f) > thresh){', 'Strict noise threshold.'),
        'noise': a('Array', '            if(tile.block() == Blocks.air && tile.floor().hasSurface() && noise(x, y + ore.id*999, scl, 1f) > thresh){', 'Precomputed noise(x, y + ore.id*999, scl, 1) per tile.'),
    }
    method_outputs = {
        'overlay': a('Array', '                    tile.setOverlay(ore);', 'Overlay tokens after setOverlay calls.'),
        'visited': a('Array', '    public void oreAround(Block ore, Block wall, int radius, float scl, float thresh){', 'Tile coordinates in iteration order.'),
        'noise_evaluated': a('int', '            if(tile.block() == Blocks.air && tile.floor().hasSurface() && noise(x, y + ore.id*999, scl, 1f) > thresh){', 'How often the noise leg was reached (short-circuit pin).'),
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
        ('N2804', OWNER, 'source_basic_generator_ore_around_state', JAVA_FILE, 'mindustry.maps.generators.BasicGenerator', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed BasicGenerator.oreAround(Block, Block, int, float, float) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed BasicGenerator.oreAround(Block, Block, int, float, float) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2804', {})
    source_symbols.upsert_source_slice(GODOT, 'N2804', dict(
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
