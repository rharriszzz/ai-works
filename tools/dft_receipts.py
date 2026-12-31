"""Compare the December 30 Big O Speedrun DFT receipts with their archived logs.

Run python3 tools/dft_receipts.py. This authenticates no publisher and runs no
Lean code. It checks agreement between the board, its archives and the pinned
verifier challenge. The two submissions request different target bounds.
"""
from datetime import datetime
from hashlib import sha256
from io import BytesIO
import json
from urllib.request import urlopen
from zipfile import ZipFile
from zoneinfo import ZoneInfo


BASE = "https://bigospeedrun.com/sources/"
RAW = "https://raw.githubusercontent.com/bigospeedrun/verifier/"
RUNS = {
    453: (52831822433, "loglogpow:0+", "381102d607a71ab4c2de52fad2de2afa74dcbd43"),
    454: (52873279155, "1/2", "76cb19c486ebc5dcc5cb2686f52b2cd33b1ff16d"),
}
AXIOMS = ["propext", "Classical.choice", "Quot.sound"]
CHALLENGE = "3a646acd3ac9cf6ff93e29cc363dbfea0c8953a2e1415f7965bd86e8b2ee62a3"


def target(base, bound):
    """Rebuild just the two challenge *statements*, including exact whitespace.

    See bigospeedrun/verifier, scripts/submissions.py, challenge_source at
    85bbf27f. The verifier generates an unproved challenge to compare against
    the entrant's proved theorem. Do not run downloaded scripts or Lean files.
    """
    statements = {
        "loglogpow:0+": """
    ∃ order solve W, DFTProgram order solve W ∧
      ∀ e : ℝ, 0 < e →
        (fun n : ℕ => (W n : ℝ)) =O[atTop]
          (fun n : ℕ => (n : ℝ) * Real.sqrt (Real.log (n : ℝ)) *
            Real.log (Real.log (n : ℝ)) ^ ((0 : ℝ) / 1 + e))""",
        "1/2": """ ∃ order solve W, DFTProgram order solve W ∧
    (fun n : ℕ => (W n : ℝ)) =O[atTop]
      (fun n : ℕ => (n : ℝ) * (Real.log (n : ℝ)) ^ (1 - (1 : ℝ) / 2))""",
    }
    suffix = ("\n-- Big O Speedrun exact-bound target; generated from validated integers.\n"
              "open OAI.PowerSaving Filter Asymptotics\n\ntheorem Race.bound :"
              + statements[bound] + " := by\n  sorry\n")
    return base + suffix.encode()


def fetch(url):
    with urlopen(url, timeout=30) as response:
        return response.read()


def match(value, expected, label):
    if value != expected:
        raise ValueError(f"Check {label}")


def digest(data, expected, label):
    match(sha256(data).hexdigest(), expected, label)


def audit_logs(logs, receipt):
    hashes = receipt["artifact_sha256"]
    match(sorted(logs.namelist()), sorted([*hashes, "receipt.json"]), "archive contents")
    for filename, checksum in hashes.items():
        digest(logs.read(filename), checksum, filename)
    match(receipt["theorem_names"], ["Race.bound"], "theorem name")
    theorem = receipt["theorems"]["Race.bound"]
    for kernel, message in [("lean", b"Lean default kernel accepts the solution"),
                            ("nanoda", b"nanoda kernel accepts the solution")]:
        match(theorem[kernel + "_kernel"], "passed", kernel)
        lines = logs.read(kernel + ".log").splitlines()
        if message not in lines or b"Finished with result: success" not in lines:
            raise ValueError(f"Check {kernel} acceptance")
    match(theorem["reported_axioms"], AXIOMS, "permitted axioms")
    match(receipt["axiom_audit"]["exit_code"], 0, "audit result")
    line = "'Race.bound' depends on axioms: [" + ", ".join(AXIOMS) + "]"
    if line.encode() not in logs.read("audit.log").splitlines():
        raise ValueError("Check audit log")
    return len(hashes)


def inspect_run(pr):
    run, bound, commit = RUNS[pr]
    prefix = BASE + f"direct-pr-{pr}-{run}-1-final"
    board = json.loads(fetch(prefix + ".json"))
    source = json.loads(fetch(prefix + "-source.json"))
    raw = fetch(prefix + ".zip")
    digest(raw, board["artifact_sha256"], "outer archive")
    with ZipFile(BytesIO(raw)) as archive:
        parts = {}
        for kind in ("proof", "result"):
            part = archive.read(kind + "-artifact.zip")
            expected = source[kind + "_artifact"]["digest"]
            digest(part, expected.removeprefix("sha256:"), kind)
            parts[kind] = BytesIO(part)
    with ZipFile(parts["result"]) as records:
        envelope = json.loads(records.read(f"pr-submission-{pr}.json"))
        match(envelope, source["envelope"], "published record")
    with ZipFile(parts["proof"]) as logs:
        data = logs.read("receipt.json")
        digest(data, envelope["receipt_sha256"], "receipt.json")
        receipt = json.loads(data)
        match(receipt, envelope["receipt"], "embedded receipt")
        count = audit_logs(logs, receipt)
    for field, expected in [("status", "passed"), ("verification_stage", "final"),
                            ("test_only", False), ("checked_at", board["checked_at"]),
                            ("run_url", board["receipt_url"])]:
        match(receipt[field], expected, field)
    match(receipt["request"]["commit"], commit, "source commit")
    submission = receipt["request"]["direct_submission"]
    match((submission["problem"], submission["bound"]), ("dft", bound), "target")
    profile = receipt["profile"]
    match(profile["challenge_sha256"], CHALLENGE, "pinned challenge")
    challenge = fetch(RAW + receipt["verifier_commit"] + "/" + profile["challenge_file"])
    digest(challenge, profile["challenge_sha256"], "challenge")
    digest(target(challenge, bound), receipt["generated_challenge_sha256"], "generated target")
    stamp = datetime.fromisoformat(board["checked_at"].replace("Z", "+00:00"))
    eastern = stamp.astimezone(ZoneInfo("America/New_York"))
    print(f"PR {pr} · {eastern:%Y-%m-%d %H:%M:%S %Z} · {bound} · {count} files match")
    print("  Challenge", profile["challenge_sha256"], "generated target",
          receipt["generated_challenge_sha256"])
    return stamp, profile["challenge_sha256"], receipt["generated_challenge_sha256"]


if __name__ == "__main__":
    a, b = (inspect_run(pr) for pr in RUNS)
    match(a[1], b[1], "common challenge")
    if a[2] == b[2]:
        raise ValueError("Expected two different generated targets")
    print("Elapsed between final receipts:", b[0] - a[0])
