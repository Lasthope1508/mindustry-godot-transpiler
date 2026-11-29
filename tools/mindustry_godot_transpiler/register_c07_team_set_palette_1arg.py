"""Register Team.setPalette(Color) 1-arg (N2502).

Team.setPalette(Color) (Team.java:143-146)
is one slice (batch C8):
    public void setPalette(Color color){
        setPalette(color, color.cpy().mul(0.75f), color.cpy().mul(0.5f));
        hasPalette = false;
    }
A MUTATOR, ported as a state transform: the GD function
takes the one palette color as an RRGGBBAA hex string
(the N2497 precedent -- arc Color.toString() is
RRGGBBAA), derives pal2 = color.cpy().mul(0.75f) and
pal3 = color.cpy().mul(0.5f), delegates to the 3-arg
setPalette (N2497, source_team_set_palette_state),
and then overrides has_palette to false -- the final
state has hasPalette=false despite the delegate
setting true. It reads no previous state: color,
palette[0..2], palettei[0..2] and hasPalette are all
overwritten by the delegate + override, so no
previous-state input exists. arc Color.mul(float)
(arc-core Color.java:403-408) multiplies ONLY r, g, b
-- never alpha -- and then clamps to [0, 1]
(Color.java:451+); cpy() (Color.java:1017-1018)
copies first, so the input color is never mutated.
The derived bytes are computed by the GD function
itself in float32: byte -> byte/255f (Color.valueOf,
Color.java:122-131) -> * 0.75f / 0.5f -> (int)(f *
255) (Color.rgba8888, Color.java:211-213), rounded
through PackedFloat32Array at each float32 step
(GDScript floats are float64) -- verified against an
independent Python float32 reference for all 256 byte
values x both factors, 0 mismatches. The palettei
packing is the 3-arg delegate's own work (N2497),
never recomputed here. Colors are normalized to
lowercase 8-char RRGGBBAA: a 6-char hex defaults
alpha to ff and a leading '#' is stripped, exactly
the Color.valueOf rule, via the shared
_team_color_hex8 helper (N2497). TRAP: hasPalette =
false comes AFTER the delegate -- the test pins the
ordering (the delegate's has_palette=true must not
survive). One GD function on the existing file
SourceTeamsRuntimeState.gd (home of N2456 Team.get,
N2494 Team.localized, N2488 Team.coloredName, N2497
Team.setPalette 3-arg and N2463 Team.compareTo),
placed between source_team_colored_name_state and
source_team_set_palette_state because the 1-arg
setPalette() (:143-146) comes after coloredName()
(:139-141) and before the 3-arg setPalette()
(:148-157) in Team.java. One slice source: Team.java.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
TEAM = 'core/src/mindustry/game/Team.java'
PROOF = '/root/C07TeamSetPalette1ArgProof'
SET_PALETTE_1ARG_OWNER = 'SourceTeamsRuntimeState.source_team_set_palette_1arg_state'
TESTS = ['test_c07_team_set_palette_1arg_registration', 'test_all_c07_team_set_palette_1arg_input_evidence_is_exact', 'test_team_set_palette_1arg_state', 'test_reference_graph_and_actual_c07_team_set_palette_1arg']
# The 1 slice source the N2502 test checks exact_exprs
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
    '    public void setPalette(Color color){',
    '        setPalette(color, color.cpy().mul(0.75f), color.cpy().mul(0.5f));',
    '        hasPalette = false;',
    '    }',
]
JAVA_METHOD = 'Team.setPalette(Color)'

DEFERRED = [
    'The 3-arg delegate setPalette(Color, Color, Color) is N2497 (source_team_set_palette_state): this slice delegates to it and does NOT re-port the 3-arg transform, the hex normalization (_team_color_hex8) or the palettei packing -- only the two float32 derivations and the has_palette=false override belong here.',
    'The derived pal2/pal3 bytes are computed by the GD function itself in float32 (byte -> byte/255f (Color.valueOf) -> * 0.75f / 0.5f (Color.mul, RGB only, never alpha, then clamp [0, 1]) -> (int)(f * 255) (Color.rgba8888)), rounded through PackedFloat32Array at each float32 step because GDScript floats are float64 -- verified against an independent Python float32 reference for all 256 byte values x both factors (0 mismatches); never scale bytes 0-255 directly.',
    'Colors are modeled as RRGGBBAA hex strings (the N2488 coloredName precedent, arc Color.toString()); a 6-char hex defaults alpha to ff and a leading "#" is stripped, exactly the Color.valueOf rule (arc-core Color.java:122-131), via the shared _team_color_hex8 helper.',
    'The 3-arg Team constructor (Team.java:62-71) calls this 1-arg setPalette(color) at line 70, so single-color teams (derelict, green, blue, neoplastic) get their palette from this slice -- the constructor itself (id/name/color wiring, baseTeams/all registration) belongs to a later constructor slice, not this one.',
    'Team.setPalette() Windows Godot proof -- debt in GOAL.md section 5: the N2502 proof runs headless on Linux here and waits for a Windows Godot run.',
]


def definitions():
    def a(typ, expr, rule, source=TEAM, **extra):
        return backed(typ, source, expr, rule, **extra)

    set_palette_1arg_inputs = {
        'color_hex': a('String', '        setPalette(color, color.cpy().mul(0.75f), color.cpy().mul(0.5f));', 'The single palette color (Team.java:144, the delegate call): it becomes pal1, and pal2/pal3 are derived from it by arc Color.mul (0.75f / 0.5f, RGB only). It arrives as an RRGGBBAA hex string (the N2488 coloredName precedent, arc Color.toString()); a 6-char hex defaults alpha to ff per Color.valueOf (arc-core Color.java:122-131).'),
    }
    set_palette_1arg_outputs = {
        'color': a('String', '        color.set(pal1);', 'The team color after the call: the delegate (Team.java:149, `color.set(pal1);`) copies pal1, and pal1 IS the input color, normalized to lowercase 8-char RRGGBBAA.'),
        'palette': a('Array', '        palette[0].set(pal1);', 'The palette after the call (Team.java:150-152, `palette[0].set(pal1); palette[1].set(pal2); palette[2].set(pal3);` via the delegate): [input color, input color mul 0.75f, input color mul 0.5f], each normalized to lowercase 8-char RRGGBBAA, alpha preserved in the derived colors.'),
        'palettei': a('Array', '            palettei[i] = palette[i].rgba();', 'The packed palette ints after the call (Team.java:154, `palettei[i] = palette[i].rgba();` via the delegate): arc Color.rgba8888 (Color.java:211-213) of each palette color, computed by the 3-arg delegate from the derived hexes, returned as signed int32 values.'),
        'has_palette': a('bool', '        hasPalette = false;', 'Whether the team has a palette after the call (Team.java:145, `hasPalette = false;`): always false for the 1-arg form -- the override comes AFTER the delegate, which sets it true (Team.java:156).'),
    }
    return set_palette_1arg_inputs, set_palette_1arg_outputs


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
    set_palette_1arg_inputs, set_palette_1arg_outputs = definitions()

    entries = [
        ('N2502', SET_PALETTE_1ARG_OWNER, 'source_team_set_palette_1arg_state', TEAM, 'mindustry.game.Team', JAVA_METHOD, set_palette_1arg_inputs, set_palette_1arg_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Team.setPalette() 1-arg state from Team.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Team.setPalette() 1-arg state from Team.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2502'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2502', dict(status='done', java_source=TEAM, java_class='mindustry.game.Team', java_method=JAVA_METHOD, godot_owner=SET_PALETTE_1ARG_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2502'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
