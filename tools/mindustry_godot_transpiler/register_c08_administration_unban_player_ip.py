"""Windows-owned Administration unban state projection.
Zero source-method credit: actual generated receiver, Java reference semantics,
Groups.player lookup, and live Events.fire are not claimed by this adapter.
Unique unban declaration/mutation lines were FREE; shared save/getCreateInfo,
iteration and generic return lines are dependency evidence, not another owner.
"""
import json
import sys
from pathlib import Path
from mindustry_port import source_symbols
from register_liquid_consumer_hydration import backed
ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
SLICE = 'N3026'
METHOD = 'Administration.unbanPlayerIP(String)'
OWNER = 'SourceAdministrationState.source_administration_unban_player_ip_state'
PREFIX = 'source_administration_unban_player_ip'
PROOF = '/root/C08AdministrationUnbanPlayerIpProof'
JAVA = 'core/src/mindustry/net/Administration.java'
EXPRS = ['    public boolean unbanPlayerIP(String ip){', '        boolean found = bannedIPs.contains(ip, false);', '', '        for(PlayerInfo info : playerInfo.values()){', '            if(info.ips.contains(ip, false)){', '                info.banned = false;', '                found = true;', '            }', '        }', '', '        bannedIPs.remove(ip, false);', '', '        if(found){', '            save();', '            Events.fire(new PlayerIpUnbanEvent(ip));', '        }', '        return found;', '    }']
TESTS = ['test_registration', 'test_source_authority', 'test_actual_godot']
ARG = 'ip'

def append_new(path, collection, additions):
    # Preserve every existing byte/value/order. Never rewrite unrelated JSON.
    text=path.read_text(encoding='utf-8')
    document=json.loads(text); old=document[collection]
    for key,value in additions.items():
        if key in old:
            if old[key] != value: raise ValueError('Existing key differs: '+key)
            continue
        marker=json.dumps(collection)+':'
        start=text.index('{', text.index(marker)+len(marker))
        _,length=json.JSONDecoder().raw_decode(text[start:]); end=start+length-1
        insertion=json.dumps({key:value},ensure_ascii=True,indent=2)[2:-2]
        # indent the dictionary member by one additional level
        insertion='\n'.join('  '+line for line in insertion.splitlines())
        text=text[:end].rstrip()+',\n'+insertion+'\n  '+text[end:]
        old[key]=value
    path.write_text(text,encoding='utf-8',newline='')

def definitions():
    def field(t,e,rule): return backed(t,JAVA,e,rule,used_by=[OWNER])
    inputs={ARG:field('String',EXPRS[0],'Exact unban method argument; non-null string frame boundary.'),
            'state':field('Dictionary',EXPRS[0],'Existing Administration frame: player_info, banned_ips, modified; aliased mutation.')}
    outputs={'state':field('Dictionary',EXPRS[0],'Same input frame object after source-ordered mutations.'),
             'modified':field('bool','save();','Canonical save() marks modified; guard/no-match preserves current flag.'),
             'unbanned':field('bool','return found;' if ARG=='ip' else 'return true;','Source boolean result; getCreateInfo precedes the ID guard.'),
             'event_fired':field('bool',next(e for e in EXPRS if 'Events.fire' in e),'Call-plan observation only: live event dispatch and player lookup remain open.')}
    return inputs,outputs

def verify():
    java=(ROOT/'mindustry-upstream'/JAVA).read_text(encoding='utf-8')
    assert '\n'.join(EXPRS) in java
    for fields in definitions():
        for value in fields.values(): assert value['java_expr'] in java
    print('Exact whole Java method and all field expressions PASS')

def main():
    verify(); g=GODOT/'src/generated'; symbols={}; schemas={}
    inputs,outputs=definitions();names=[]
    for suffix,fields in [('input',inputs),('result',outputs)]:
        name=PREFIX+'_'+suffix
        schemas[name]=dict(status='active',owner=OWNER,source_slice=SLICE,keys=fields,runtime_proof=PROOF,rule='Source-backed unban state projection; no generated/live closure claim.')
        for key,value in fields.items():
            symbol=name+'.'+key; names.append(symbol)
            symbols[symbol]=dict(status='source-backed',godot_owner=OWNER,godot_symbol=symbol,java_source=JAVA,java_method=METHOD,java_expr=value['java_expr'],rule=value['rule'],tests=TESTS,runtime_proof=PROOF)
    contract=dict(status='active',source_slice=SLICE,java_source=JAVA,source_method=METHOD,params=[dict(name=k,type=v['type'],schema=PREFIX+'_input.'+k) for k,v in inputs.items()],return_type='Dictionary',return_keys=list(outputs),tests=TESTS,runtime_proof=PROOF,rule='State adapter only; generated receiver and live Events.fire are deferred.')
    row=dict(status='done',java_source=JAVA,java_class='mindustry.net.Administration',java_method=METHOD,godot_owner=OWNER,exact_exprs=EXPRS,source_symbols=names,tests=TESTS,runtime_proof=PROOF,source_method_credit=0,deferred_exprs=['Generated Administration receiver binding and live server lifecycle remain open.','event_fired is a call-plan marker, not execution of Events.fire or Groups.player lookup.','No additional OS run required after actual matching Godot evidence passes.'])
    append_new(g/'source_symbol_registry.json','symbols',symbols)
    append_new(g/'source_state_schema.json','schemas',schemas)
    append_new(g/'source_api_contracts.json','contracts',{OWNER:contract})
    append_new(g/'source_slice_ledger.json','slices',{SLICE:row})
    source_symbols.write_source_symbol_audit_report(GODOT)

if __name__=='__main__':
    if '--verify' in sys.argv: verify()
    else: main()
