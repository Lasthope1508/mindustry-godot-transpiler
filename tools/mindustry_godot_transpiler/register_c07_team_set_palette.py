"""Register Team.setPalette(Color, Color, Color) (N2497).

Team.setPalette(Color, Color, Color) (Team.java:148-157)
is one slice (batch C8):
    public void setPalette(Color pal1, Color pal2, Color pal3){
        color.set(pal1);
        palette[0].set(pal1);
        palette[1].set(pal2);
        palette[2].set(pal3);
        for(int i = 0; i < 3; i++){
            palettei[i] = palette[i].rgba();
        }
        hasPalette = true;
    }
A MUTATOR, ported as a state transform: the GD function
takes the three palette colors as RRGGBBAA hex strings
(the N2488 coloredName precedent -- arc Color.toString()
is RRGGBBAA) and returns the whole post-call team color
state (color, palette, palettei, has_palette). It reads
no previous state: color, palette[0..2], palettei[0..2]
and hasPalette are all overwritten unconditionally, so
no previous-state input exists. The palettei packing is
computed by the GD function itself from the hex bytes
via arc Color.rgba8888 (arc-core Color.java:211-213):
`((int)(r * 255) << 24) | ((int)(g * 255) << 16) |
((int)(b * 255) << 8) | (int)(a * 255)` -- never taken
as a precomputed input. The float32 round-trip byte ->
byte/255f (Color.valueOf, Color.java:122-131) ->
(int)(f * 255) is exact for all 256 byte values
(verified by an independent Python float32 reference),
so direct byte packing IS the Java result; the packed
value is returned as a signed int32 (0xffd37fff ->
-2916353). Colors are normalized to lowercase 8-char
RRGGBBAA: a 6-char hex defaults alpha to ff and a
leading '#' is stripped, exactly the Color.valueOf
rule. TRAP: the 1-arg overload setPalette(Color)
(Team.java:143-146) is a SEPARATE later slice -- it
delegates to this 3-arg form and then sets
hasPalette = false, so its final state has
hasPalette=false despite the delegate setting true.
One GD function on the existing file
SourceTeamsRuntimeState.gd (home of N2456 Team.get,
N2494 Team.localized, N2488 Team.coloredName and
N2463 Team.compareTo), placed between
source_team_colored_name_state and
source_team_compare_to_state because coloredName()
(:139-141) comes before setPalette() (:148-157),
which comes before compareTo() (:159-162) in
Team.java. One slice source: Team.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
TEAM = 'core/src/mindustry/game/Team.java'
PROOF = '/root/C07TeamSetPaletteProof'
SET_PALETTE_OWNER = 'SourceTeamsRuntimeState.source_team_set_palette_state'
TESTS = ['test_c07_team_set_palette_registration', 'test_all_c07_team_set_palette_input_evidence_is_exact', 'test_team_set_palette_state', 'test_reference_graph_and_actual_c07_team_set_palette']
# The 1 slice source the N2497 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/game/Team.java',
]
EXACT_EXPRS = [
    'public class Team implements Comparable<Team>, Senseable{',
    '    public final Color color = new Color();',
    '    public final Color[] palette = {new Color(), new Color(), new Color()};',
    '    public final int[] palettei = new int[3];',
    '    public boolean hasPalette;',
    '    public void setPalette(Color pal1, Color pal2, Color pal3){',
    '        color.set(pal1);',
    '        palette[0].set(pal1);',
    '        palette[1].set(pal2);',
    '        palette[2].set(pal3);',
    '        for(int i = 0; i < 3; i++){',
    '            palettei[i] = palette[i].rgba();',
    '        }',
    '        hasPalette = true;',
    '    }',
]
JAVA_METHOD = 'Team.setPalette(Color, Color, Color)'

DEFERRED = [
    'The 1-arg overload setPalette(Color) (Team.java:143-146) is a SEPARATE later slice: it delegates to this 3-arg setPalette and then sets hasPalette = false, so its final state has hasPalette=false despite the delegate setting true -- it must NOT be folded into this slice.',
    'The palettei packing is computed by the GD function itself from the hex inputs via arc Color.rgba8888 (arc-core Color.java:211-213), never taken as a precomputed input: the float32 round-trip byte -> byte/255f (Color.valueOf) -> (int)(f * 255) is exact for all 256 byte values (verified by an independent Python float32 reference), so direct byte packing equals the Java result; values are returned as signed int32.',
    'Colors are modeled as RRGGBBAA hex strings (the N2488 coloredName precedent, arc Color.toString()); a 6-char hex defaults alpha to ff and a leading "#" is stripped, exactly the Color.valueOf rule (arc-core Color.java:122-131).',
    'The 4-arg Team constructor (Team.java:74-79) calls setPalette(pal1, pal2, pal3) and then re-sets this.color to its own color argument, so the constructed team color is NOT pal1 -- that ordering belongs to a later constructor slice, not this one.',
    'Team.setPalette() Windows Godot proof -- debt in GOAL.md section 5: the N2497 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=TEAM, **extra):
        return backed(typ, source, expr, rule, **extra)

    set_palette_inputs = {
        'pal1_hex': a('String', '        color.set(pal1);', 'The first palette color (Team.java:149, `color.set(pal1);`): it becomes both the team color and palette[0]. It arrives as an RRGGBBAA hex string (the N2488 coloredName precedent, arc Color.toString()); a 6-char hex defaults alpha to ff per Color.valueOf (arc-core Color.java:122-131).'),
        'pal2_hex': a('String', '        palette[1].set(pal2);', 'The second palette color (Team.java:151, `palette[1].set(pal2);`): it becomes palette[1]. It arrives as an RRGGBBAA hex string (the N2488 coloredName precedent, arc Color.toString()); a 6-char hex defaults alpha to ff per Color.valueOf (arc-core Color.java:122-131).'),
        'pal3_hex': a('String', '        palette[2].set(pal3);', 'The third palette color (Team.java:152, `palette[2].set(pal3);`): it becomes palette[2]. It arrives as an RRGGBBAA hex string (the N2488 coloredName precedent, arc Color.toString()); a 6-char hex defaults alpha to ff per Color.valueOf (arc-core Color.java:122-131).'),
    }
    set_palette_outputs = {
        'color': a('String', '        color.set(pal1);', 'The team color after the call (Team.java:149, `color.set(pal1);`): Color.set copies the components, so the color IS pal1, normalized to lowercase 8-char RRGGBBAA.'),
        'palette': a('Array', '    public final Color[] palette = {new Color(), new Color(), new Color()};', 'The palette after the call (Team.java:150-152, `palette[0].set(pal1); palette[1].set(pal2); palette[2].set(pal3);`): the three input colors in order, each normalized to lowercase 8-char RRGGBBAA.'),
        'palettei': a('Array', '            palettei[i] = palette[i].rgba();', 'The packed palette ints after the call (Team.java:154, `palettei[i] = palette[i].rgba();`): arc Color.rgba8888 (Color.java:211-213) of each palette color, computed by the GD function from the hex bytes, returned as signed int32 values.'),
        'has_palette': a('bool', '        hasPalette = true;', 'Whether the team has a palette after the call (Team.java:156, `hasPalette = true;`): always true for the 3-arg form -- contrast the 1-arg overload, which sets it false after delegating.'),
    }
    return set_palette_inputs, set_palette_outputs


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
    set_palette_inputs, set_palette_outputs = definitions()

    entries = [
        ('N2497', SET_PALETTE_OWNER, 'source_team_set_palette_state', TEAM, 'mindustry.game.Team', JAVA_METHOD, set_palette_inputs, set_palette_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Team.setPalette() state from Team.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Team.setPalette() state from Team.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2497'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2497', dict(status='done', java_source=TEAM, java_class='mindustry.game.Team', java_method=JAVA_METHOD, godot_owner=SET_PALETTE_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2497'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
