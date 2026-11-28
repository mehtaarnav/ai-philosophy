"""Mechanical evidence gate for handoff responses; never executes candidate code on host."""
import hashlib
from pathlib import Path, PurePosixPath
import json
import re
import subprocess
import tempfile
import uuid
import selectors
import time

ALLOWED_AX = {"propext", "Classical.choice", "Quot.sound"}
EXTENSIONS = {".md", ".txt", ".json", ".csv", ".py", ".mjs", ".lean"}
EXEC = {".py": ("python:3.12-slim", "python3"),
        ".mjs": ("node:22-bookworm-slim", "node"),
        ".lean": ("arena-lean:4.19.0", "lean-pinned")}
MAX_FILES, MAX_FILE = 20, 200_000

def safe_name(name):
    if not isinstance(name, str) or "\\" in name or len(name)>180 or not name:
        raise ValueError("bad artifact path")
    p = PurePosixPath(name)
    if str(p)!=name or p.is_absolute() or any(x.startswith(".") for x in p.parts):
        raise ValueError("unsafe artifact path")
    if p.suffix not in EXTENSIONS:
        raise ValueError("unsupported artifact extension")
    return p

def axiom_audit(stdout, names):
    for name in names:
        pat = r"(?m)^'" + re.escape(name) + r"' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)\s*$"
        matches = re.findall(pat, stdout)
        if len(matches)!=1:
            return False
        if not {s.strip() for s in matches[0].split(",") if s.strip()} <= ALLOWED_AX:
            return False
    return bool(names)

def docker_execute(folder, rel, image, entrypoint):
    # Candidate container sees only a disposable read-only artifact directory.
    name = "arena-" + uuid.uuid4().hex
    args = ["docker","run","--rm","--name",name,"--pull=never","--network=none",
            "--read-only","--cap-drop=ALL","--security-opt=no-new-privileges","--log-driver=none",
            "--pids-limit=64","--memory=768m","--cpus=1","--user=65534:65534",
            "--tmpfs","/tmp:rw,nosuid,nodev,size=128m","--env","HOME=/tmp",
            "--env","PYTHONDONTWRITEBYTECODE=1",
            "--mount","type=bind,src="+str(folder)+",dst=/evidence,readonly",
            "-w","/evidence","--entrypoint",entrypoint,image,"/evidence/"+rel]
    try:
        # Stream with a hard output ceiling and a deadline; never print candidate
        # stdout as Actions workflow commands.
        deadline = time.monotonic()+90
        with subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT) as proc:
            output = bytearray()
            try:
                with selectors.DefaultSelector() as sel:
                    sel.register(proc.stdout, selectors.EVENT_READ)
                    while True:
                        remaining = deadline-time.monotonic()
                        if remaining<=0 or not sel.select(remaining):
                            return None
                        chunk = proc.stdout.read1(65536)
                        if not chunk:
                            break
                        output.extend(chunk)
                        if len(output)>1_000_000:
                            return None
                return bytes(output) if proc.wait(timeout=max(0.1,deadline-time.monotonic()))==0 else None
            finally:
                if proc.poll() is None:
                    proc.kill()
                    proc.wait()
    except (OSError, subprocess.TimeoutExpired):
        return None
    finally:
        try:
            subprocess.run(["docker","rm","-f",name], capture_output=True, timeout=10)
        except (OSError, subprocess.TimeoutExpired):
            pass

def verify_response(answer, executor=docker_execute):
    artifacts, checks = answer["artifacts"], answer["checks"]
    if len(artifacts)>MAX_FILES or len(checks)>MAX_FILES:
        raise ValueError("too many artifacts/checks")
    executables = set()
    with tempfile.TemporaryDirectory(prefix="arena-evidence-") as tmp:
        folder = Path(tmp)
        folder.chmod(0o755)
        for name, content in artifacts.items():
            path = safe_name(name)
            if not isinstance(content,str) or len(content.encode("utf-8"))>MAX_FILE:
                raise ValueError("artifact must be bounded UTF-8 text")
            dest = folder.joinpath(*path.parts)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content, encoding="utf-8")
            dest.chmod(0o644)
            if path.suffix in EXEC:
                executables.add(name)
        seen, results = set(), []
        for check in checks:
            if not isinstance(check,dict) or set(check)-{"file","theorems"}:
                raise ValueError("checks may only name executable files and Lean theorems")
            name = check.get("file")
            path = safe_name(name)
            if name not in executables or name in seen:
                raise ValueError("invalid or duplicate executable check")
            seen.add(name)
            image, command = EXEC[path.suffix]
            rel = name
            names = check.get("theorems",[])
            if path.suffix==".lean":
                if not isinstance(names,list) or not names or len(names)>30 or len(set(names))!=len(names):
                    raise ValueError("Lean requires a unique bounded theorem list")
                if any(not isinstance(n,str) or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_'.]*",n) for n in names):
                    raise ValueError("invalid theorem name")
                src = artifacts[name]
                if re.search(r"\b(sorry|admit|axiom|unsafe|native_decide|run_tac|elab|macro)\b",src):
                    raise ValueError("prohibited Lean token")
                audit = folder / ("arena_audit_"+hashlib.sha256(name.encode()).hexdigest()[:16]+".lean")
                if audit.exists():
                    raise ValueError("reserved audit path")
                audit.write_text(src+"\n"+"\n".join("#print axioms "+n for n in names)+"\n",encoding="utf-8")
                audit.chmod(0o644)
                rel = audit.name
            elif names:
                raise ValueError("theorem list is only for Lean")
            first = executor(folder,rel,image,command)
            second = executor(folder,rel,image,command)
            passed = first is not None and first==second
            if passed and path.suffix==".lean":
                passed = axiom_audit(first.decode("utf-8",errors="replace"),names)
            results.append({"file":name,"passed":passed,
                            "stdout_sha256":hashlib.sha256(first).hexdigest() if passed else None})
        if executables != seen:
            raise ValueError("each executable requires exactly one check")
    return {"passed":all(x["passed"] for x in results),
            "scope":"repeatable isolated execution" if results else "text integrity only",
            "checks":results,
            "note":"Not a certification of empirical truth, novelty, significance or adversarial Lean proof validity."}

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("response",type=Path)
    a=p.parse_args()
    result=verify_response(json.loads(a.response.read_text())["answer"])
    print(json.dumps(result,indent=2))
    raise SystemExit(0 if result["passed"] else 1)
