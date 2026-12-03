"""Register N3001 ColorMapper.get(int color) + load().

Mindustry ColorMapper.java:9-23 at2bdedfed25932ebf11330d3584092c50e2e26d96;
Arc Color/IntMap atf30acd23ece4b626b755660d56c1b0d4aaf46aed.
Class/signatures/body literals were unowned before allocation; no twin-register.
Ordered blocks are explicit two-field projections of block identity and its
precomputed mapColor.rgba() result. Same map identity is cleared and refilled;
last duplicate wins and opaque black255 is forced to Blocks.air after rows.
An existing null map value is not absence. Java load returns void; the state
helper envelope does not claim a Java return value or live bootstrap wiring.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
SOURCE = 'core/src/mindustry/world/ColorMapper.java'
COLOR = 'arc-core/src/arc/graphics/Color.java'
INT_MAP = 'arc-core/src/arc/struct/IntMap.java'
PROOF = '/root/C08ColorMapperProof'
GET_OWNER = 'SourceColorMapperState.source_color_mapper_get_state'
LOAD_OWNER = 'SourceColorMapperState.source_color_mapper_load_state'
JAVA_METHOD = 'ColorMapper.get(int color)/ColorMapper.load()'
TESTS = [
    'test_c08_color_mapper_registration',
    'test_all_c08_color_mapper_evidence_is_exact',
    'test_color_mapper_contract_projection_and_constant_evidence',
    'test_reference_graph_and_actual_c08_color_mapper',
]
EXACT_EXPRS = [
    '    public static Block get(int color){',
    '        return color2block.get(color, Blocks.air);',
    '    public static void load(){',
    '        color2block.clear();',
    '        for(Block block : Vars.content.blocks()){',
    '            color2block.put(block.mapColor.rgba(), block);',
    '        color2block.put(Color.rgba8888(0, 0, 0, 1), Blocks.air);',
]
DEPENDENCY_EXPRS = [
    (COLOR, 'public static int rgba8888(float r, float g, float b, float a){'),
    (INT_MAP, 'public V get(int key, V defaultValue){'),
    (INT_MAP, 'if(!hasZeroValue) return defaultValue;'),
    (INT_MAP, 'return zeroValue;'),
    (INT_MAP, 'return valueTable[index];'),
    (INT_MAP, 'if(keyTable[i] == key) return valueTable[i];'),
    (INT_MAP, 'return defaultValue;'),
]
DEFERRED = [
    'Pure source-method state helpers only. Generated ColorMapper.java_method_get_0/java_method_load_1 remain null; real ColorMapper bootstrap/content enumeration and generated dispatch are deferred. No PortGame or other family is edited.',
    'blocks is an ordered Array of explicit {block, rgba} projections. rgba is the precomputed block.mapColor.rgba() int. Full Color.rgba()/rgba8888 channel conversion, IntMap bucket/collision/capacity mechanics and ContentLoader.blocks() integration are not implemented by this bundle.',
    'Opaque black255 is derived from Arc Color.rgba8888(0,0,0,1) at Color.java:211-213, using its exact multiplication/cast/shift formula, and applied after all block rows. This constant is not a gameplay default.',
    'Arc IntMap.get at330-350 distinguishes an absent key from a present null, including key0; the helper preserves that behavior and accepts signed int keys without clamping/normalization.',
    'Java load() returns void. The result color2block is a state transport envelope exposing the same mutated map identity, not a claim that Java returns a new map.',
    'Actual Godot PASS on Linux OR Windows for this implementation suffices; no second-platform proof debt.',
]


def definitions():
    def a(typ, expr, rule, source=SOURCE, **extra):
        return backed(typ, source, expr, rule, **extra)

    rows = {
        'block': a('Variant', 'for(Block block : Vars.content.blocks()){', 'Actual Block reference from the ordered content iteration; retain identity, not a fabricated ID or clone.'),
        'rgba': a('int', 'color2block.put(block.mapColor.rgba(), block);', 'Source-backed projection of precomputed block.mapColor.rgba() packed int; no channel conversion or normalization in this helper.'),
    }
    constants = {
        'opaque_black_rgba': a('int', 'return ((int)(r * 255) << 24) | ((int)(g * 255) << 16) | ((int)(b * 255) << 8) | (int)(a * 255);', 'Arc rgba8888 formula evaluated at ColorMapper.java:22 call (0,0,0,1) gives255 (0x000000ff). Used as SourceColorMapperState.OPAQUE_BLACK_RGBA after block rows, not an invented default.', source=COLOR),
    }
    get_inputs = {
        'color2block': a('Dictionary', 'private static final IntMap<Block> color2block = new IntMap<>();', 'Existing static mutable int-to-Block map projected as Dictionary; read-only in get. Present null and zero/signed keys are preserved.'),
        'color': a('int', 'public static Block get(int color){', 'Exact packed int lookup key; no tolerance, clamp or unsigned conversion.'),
        'air': a('Variant', 'return color2block.get(color, Blocks.air);', 'Actual Blocks.air reference supplied by caller; used only for an absent key, never to replace stored null.'),
    }
    get_outputs = {
        'block': a('Variant', 'return color2block.get(color, Blocks.air);', 'Present value verbatim (including null), otherwise exact supplied Blocks.air identity; map unchanged.'),
    }
    load_inputs = {
        'color2block': a('Dictionary', 'color2block.clear();', 'Existing static map container to clear and refill in place; object identity retained.'),
        'blocks': a('Array', 'for(Block block : Vars.content.blocks()){', 'Ordered source content rows with block identity and precomputed packed mapColor.rgba(); last duplicate wins.', schema='source_color_mapper_block_color'),
        'air': a('Variant', 'color2block.put(Color.rgba8888(0, 0, 0, 1), Blocks.air);', 'Actual Blocks.air identity assigned to opaque black after every content row.'),
    }
    load_outputs = {
        'color2block': a('Dictionary', 'color2block.put(Color.rgba8888(0, 0, 0, 1), Blocks.air);', 'State envelope exposing the original mutated map after clear, ordered puts and final black->air; Java load returns void.'),
    }
    return rows, constants, get_inputs, get_outputs, load_inputs, load_outputs


def source_text(source):
    upstream = 'arc-upstream' if source.startswith('arc-core/') else 'mindustry-upstream'
    return (ROOT / upstream / source).read_text(encoding='utf-8')


def verify():
    evidence = [(SOURCE, expr) for expr in EXACT_EXPRS] + list(DEPENDENCY_EXPRS)
    for keys in definitions():
        evidence.extend((meta['java_source'], meta['java_expr']) for meta in keys.values())
    missing = [(source, expr) for source, expr in evidence if expr not in source_text(source)]
    for source, expr in missing:
        print('MISSING: %s: %s' % (source, expr))
    print('%d/%d exprs present' % (len(evidence) - len(missing), len(evidence)))
    return int(bool(missing))


def main():
    assert verify() == 0, 'Upstream evidence changed; do not register'
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    if 'N3001' in ledger:
        assert ledger['N3001']['java_method'] == JAVA_METHOD and ledger['N3001']['godot_owner'] == GET_OWNER, 'N3001 belongs to another slice'
    rows, constants, get_inputs, get_outputs, load_inputs, load_outputs = definitions()
    entries = [
        (GET_OWNER, 'source_color_mapper_get_state', 'ColorMapper.get(int color)', get_inputs, get_outputs),
        (LOAD_OWNER, 'source_color_mapper_load_state', 'ColorMapper.load()', load_inputs, load_outputs),
    ]
    symbols = {}
    names = []

    def schema(name, owner, method, keys):
        for field, meta in keys.items():
            meta['used_by'] = [owner]
            symbol = name + '.' + field
            names.append(symbol)
            symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
        source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice='N3001', keys=keys, runtime_proof=PROOF, rule='Source-backed ColorMapper map state, explicit ordered row projection or derived Arc constant.'))

    schema('source_color_mapper_block_color', LOAD_OWNER, 'ColorMapper.load()', rows)
    schema('source_color_mapper_constants', LOAD_OWNER, 'Color.rgba8888(float r, float g, float b, float a)', constants)
    for owner, prefix, method, inputs, outputs in entries:
        schema(prefix + '_input', owner, method, inputs)
        schema(prefix + '_result', owner, method, outputs)
        source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice='N3001', java_source=SOURCE, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type='Dictionary', return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-method state transport helper. get returns the block reference; load is Java void and exposes same mutated map via an envelope. Generated dispatch/live bootstrap and callee internals are deferred.'))
    source_symbols.upsert_source_slice(GODOT, 'N3001', dict(status='done', java_source=SOURCE, java_class='mindustry.world.ColorMapper', java_method=JAVA_METHOD, godot_owner=GET_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=names, tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))
    source_symbols.upsert_source_symbols(GODOT, symbols)
    audit_path = GODOT / 'src/generated/source_symbol_audit_report.json'
    audit_before = audit_path.read_bytes()
    audit_after = source_symbols.write_source_symbol_audit_report(GODOT)
    previous = json.loads(audit_before)
    def audit_content(value):
        value = dict(value)
        value['sourceFunctions'] = sorted(value.get('sourceFunctions', []), key=lambda entry: json.dumps(entry, sort_keys=True))
        return value
    if audit_content(previous) == audit_content(audit_after):
        audit_path.write_bytes(audit_before)
    manifest = json.loads((GODOT / 'src/generated/source_ssot_modules.json').read_text(encoding='utf-8'))
    modules = manifest['modules']
    new_owners = {GET_OWNER, LOAD_OWNER}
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
