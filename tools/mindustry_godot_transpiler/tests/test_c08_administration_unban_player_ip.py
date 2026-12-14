import importlib.util
import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
METHOD = 'Administration.unbanPlayerIP(String)'
OWNER = 'SourceAdministrationState.source_administration_unban_player_ip_state'
SLICE = 'N3026'
EXPRS = ['    public boolean unbanPlayerIP(String ip){', '        boolean found = bannedIPs.contains(ip, false);', '', '        for(PlayerInfo info : playerInfo.values()){', '            if(info.ips.contains(ip, false)){', '                info.banned = false;', '                found = true;', '            }', '        }', '', '        bannedIPs.remove(ip, false);', '', '        if(found){', '            save();', '            Events.fire(new PlayerIpUnbanEvent(ip));', '        }', '        return found;', '    }']

class AdministrationUnbanTests(unittest.TestCase):
    def test_registration(self):
        g=ROOT/'godot-mindustry/src/generated'
        row=json.loads((g/'source_slice_ledger.json').read_text(encoding='utf-8'))['slices'][SLICE]
        self.assertEqual(row['java_method'],METHOD)
        self.assertEqual(row['godot_owner'],OWNER)
        self.assertEqual(row['source_method_credit'],0)
        contracts=json.loads((g/'source_api_contracts.json').read_text(encoding='utf-8'))['contracts']
        self.assertEqual(contracts[OWNER]['source_slice'],SLICE)
        for e in EXPRS:
            self.assertIn(e,row['exact_exprs'])
    def test_source_authority(self):
        java=(ROOT/'mindustry-upstream/core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        self.assertIn('\n'.join(EXPRS),java)
    def test_actual_godot(self):
        engine=shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(engine)
        result=subprocess.run([engine,'--headless','--path',str(ROOT/'godot-mindustry'),'--scene','tools/runtime_proofs/C08AdministrationUnbanPlayerIpProof.tscn','--quit-after','300'],capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=180)
        output=result.stdout+result.stderr
        self.assertEqual(result.returncode,0,output)
        self.assertNotIn('ERROR:',output)
        prefix='C_08_ADMINISTRATION_UNBAN_PLAYER_IP_PROOF '
        payloads=[json.loads(l[len(prefix):]) for l in output.splitlines() if l.startswith(prefix)]
        self.assertEqual(len(payloads),1,output)
        self.assertTrue(payloads[0]['matches'],payloads)
        self.assertGreaterEqual(len(payloads[0]),12)

if __name__=='__main__': unittest.main()
