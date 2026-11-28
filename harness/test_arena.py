"""Deterministic tests and full synthetic Git-handoff replay. No model API."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from orchestrator import ROOT, PLAN, IDS, replay, contracts, stage_name, validate
from verify import safe_name, axiom_audit, verify_response

def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2)+"\n")

def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root, stderr=subprocess.DEVNULL, text=True).strip()

def commit(root, msg):
    git(root,"add",".")
    git(root,"commit","-m",msg)

class ArenaTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)/"repo"
        self.root.mkdir()
        shutil.copy(ROOT/"AGENTS.md", self.root)
        shutil.copytree(ROOT/"frontier",self.root/"frontier")
        shutil.copytree(ROOT/"harness"/"prompts",self.root/"harness"/"prompts")
        git(self.root,"init","-b","main")
        git(self.root,"config","user.email","fixture@example.invalid")
        git(self.root,"config","user.name","ARENA fixture")
        commit(self.root,"trusted base")
        self.base = git(self.root,"rev-parse","HEAD")
        git(self.root,"update-ref","refs/remotes/origin/main",self.base)
        git(self.root,"switch","-c","campaign/fixture")
        self.case_dir = self.root/"campaigns"/"fixture"
        self.out = Path(self.tmp.name)/"out"
        self.case = {"id":"fixture","owner_approved":True,"base_commit":self.base,
                     "task":"Synthetic fixture only","context":"No research was executed.",
                     "sources":[],"session_budget":"Synthetic fixtures; no model usage",
                     "max_invocations":11}
        write(self.case_dir/"case.json",self.case)
        commit(self.root,"approve synthetic fixture")

    def accept(self, i, answer=None):
        p = json.loads((self.out/"next-stage.json").read_text())
        self.assertEqual(p["stage"],stage_name(i))
        role,_ = PLAN[i]
        a = contracts(role) if answer is None else answer
        path = self.root/p["response_path"]
        write(path,{"packet_id":p["packet_id"],"answer":a,
                    "session":{"runtime":"synthetic fixture","usage":"no model calls"}})
        commit(self.root,"fixture response "+stage_name(i))

    def test_complete_cycle_and_resume(self):
        s = replay(self.root,"fixture",self.out)
        self.assertEqual(s["accepted"],0)
        original=(self.out/"next-stage.json").read_bytes()
        self.assertEqual(replay(self.root,"fixture",self.out)["accepted"],0)
        self.assertEqual((self.out/"next-stage.json").read_bytes(),original)
        for i in range(len(PLAN)):
            self.accept(i)
            s = replay(self.root,"fixture",self.out)
            self.assertEqual(s["accepted"],i+1)
            if i==3:
                # Resume from the same committed prefix into a fresh output folder.
                other=Path(self.tmp.name)/"resumed"
                self.assertEqual(replay(self.root,"fixture",other),s)
                self.assertEqual((other/"next-stage.json").read_bytes(),(self.out/"next-stage.json").read_bytes())
        self.assertEqual(s["status"],"review-required")
        self.assertFalse((self.out/"next-stage.json").exists())
        self.assertEqual(len(s["verified"]),11)

    def test_stale_packet_rejected(self):
        replay(self.root,"fixture",self.out)
        write(self.case_dir/"responses"/(stage_name(0)+".json"),
              {"packet_id":"wrong","answer":contracts("divergence"),
               "session":{"runtime":"fixture","usage":"none"}})
        commit(self.root,"stale response")
        with self.assertRaisesRegex(ValueError,"stale or wrong"):
            replay(self.root,"fixture",self.out)

    def test_gap_rejected(self):
        write(self.case_dir/"responses"/(stage_name(1)+".json"),{})
        commit(self.root,"gap")
        with self.assertRaisesRegex(ValueError,"gap"):
            replay(self.root,"fixture",self.out)

    def test_case_edit_rejected(self):
        self.case["task"]="changed after approval"
        write(self.case_dir/"case.json",self.case)
        commit(self.root,"modify approved input")
        with self.assertRaisesRegex(ValueError,"changed after"):
            replay(self.root,"fixture",self.out)

    def test_response_edit_rejected(self):
        replay(self.root,"fixture",self.out)
        self.accept(0)
        path=self.case_dir/"responses"/(stage_name(0)+".json")
        a=json.loads(path.read_text())
        a["answer"]["hypotheses"][0]["claim"]="modified"
        write(path,a)
        commit(self.root,"modify accepted response")
        with self.assertRaisesRegex(ValueError,"changed after"):
            replay(self.root,"fixture",self.out)

    def test_control_plane_diff_rejected(self):
        (self.root/"AGENTS.md").write_text("changed")
        commit(self.root,"bad control-plane edit")
        with self.assertRaisesRegex(ValueError,"outside"):
            replay(self.root,"fixture",self.out)

    def test_failed_verification_does_not_advance(self):
        replay(self.root,"fixture",self.out)
        self.accept(0)
        replay(self.root,"fixture",self.out)
        self.accept(1)
        with self.assertRaisesRegex(ValueError,"mechanical gate failed"):
            replay(self.root,"fixture",self.out,verifier=lambda a:{"passed":False,"checks":[]})
        state=json.loads((self.out/"state.json").read_text())
        self.assertEqual(state["accepted"],1)
        self.assertEqual(state["status"],"blocked")

    def test_paths_and_axioms(self):
        self.assertEqual(str(safe_name("reports/evidence.md")),"reports/evidence.md")
        for path in ("../AGENTS.md","/etc/passwd",".git/config","a/../../x.md","script.sh"):
            with self.assertRaises(ValueError):
                safe_name(path)
        self.assertTrue(axiom_audit("'t' depends on axioms: [propext, Quot.sound]\n",["t"]))
        self.assertTrue(axiom_audit("'t' does not depend on any axioms\n",["t"]))
        self.assertFalse(axiom_audit("'t' depends on axioms: [sorryAx]\n",["t"]))
        self.assertFalse(axiom_audit("",["t"]))

    def test_allocation(self):
        a=contracts("allocation")
        for item in a["decisions"]:
            item["state"]="active"
        with self.assertRaisesRegex(ValueError,"at most two"):
            validate("allocation",a)

    def test_docker_python_node(self):
        result=verify_response({"artifacts":{"witness.py":"assert 2+2==4\nprint(4)\n",
                                             "witness.mjs":"if (2+2!==4) process.exit(1); console.log(4);\n"},
                                "checks":[{"file":"witness.py"},{"file":"witness.mjs"}]})
        self.assertTrue(result["passed"],result)
        self.assertEqual(len(result["checks"]),2)
        bad=verify_response({"artifacts":{"bad.py":"raise RuntimeError('fixture rejection')"},
                             "checks":[{"file":"bad.py"}]})
        self.assertFalse(bad["passed"])
        with self.assertRaisesRegex(ValueError,"each executable"):
            verify_response({"artifacts":{"unchecked.py":"print(0)"},"checks":[]})

if __name__=="__main__":
    unittest.main(verbosity=2)
