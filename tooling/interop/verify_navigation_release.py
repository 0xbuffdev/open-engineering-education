"""Independent navigation smoke using the actual approved signed release.

Acquisition is separate. All four assets and the steward key fingerprint
are pinned from the reviewed publication and Workspace installation records.
This test never publishes, repins, or uses a disposable signing key.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess

RELEASE = "2026.11.1"
DIGEST = "57441494eb69c2ff9cb3f6029c8adc3c6a56f8c6ecabc43196c9b686e5959a6c"
COMMIT = "f2afed3e36f6ae0495e2b44a8d9337661defeda1"
KEY = "0cbd8335bf39fab19b17a7bfaa33502d121d007fca4bddd5df0f43a9c814e2ef"
ASSETS = {
    "oee-curriculum-2026.11.1.tar":
        (3768320, "931b30209a2727717af331f4fd46bfc8e637c94c4d1d95d08d6ffeee753c78d2"),
    "oee-curriculum-2026.11.1.attestation.json":
        (216, "03399b3a7b1f049ff2e09481d59dc58cc239e29130aace248e3358487d922203"),
    "oee-curriculum-2026.11.1.sig":
        (64, "8e2230b570ef555892bd387c141a7d948b4ca9f94179d0db2f6b4587befc3b47"),
    "oee-steward-ed25519-public.pem":
        (113, "e1b726c8978bc9c1fed44baa099074d35260e17826628af483668bb45e83989f"),
}


def verify_consumer(body: dict, manifest: dict, schema: dict) -> None:
    """A minimal independent consumer: JSON, schema, identity and order only."""
    from jsonschema import Draft202012Validator
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(body)
    if (body["source"]["manifestSha256"] != DIGEST or
            body["source"]["releaseId"] != RELEASE or
            body["source"]["originCommit"] != COMMIT):
        raise ValueError("navigation release identity mismatch")
    if [p["code"] for p in body["programs"]] != ["SEF", "APP", "SYS", "AI", "SEC"]:
        raise ValueError("navigation program order mismatch")
    hashes = {row["path"]: row["sha256"] for row in manifest["files"]}
    seen = set()
    electives = 0
    for program in body["programs"]:
        for course in program["courses"]:
            path = f"curriculum/{program['code']}/{course['code']}.md"
            if (course["location"]["path"] != path or
                    course["courseSha256"] != hashes.get(path) or course["code"] in seen):
                raise ValueError("navigation course identity mismatch")
            seen.add(course["code"])
            electives += course["membership"] == "elective"
    if len(seen) != 76 or electives != 11:
        raise ValueError("navigation course coverage mismatch")
    for program in body["programs"]:
        for course in program["courses"]:
            if not set(course["prerequisites"]) <= seen:
                raise ValueError("navigation prerequisite outside release")


def verify_official_navigation(executable: Path, assets: Path, outside: Path,
                               env: dict, source_root: Path) -> bytes:
    from copy import deepcopy

    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    from jsonschema import ValidationError
    from tooling.oee_toolkit.release_archive import install_verified_archive
    from tooling.oee_toolkit.release_source import resolve_release

    bodies = []
    for name, (size, digest) in ASSETS.items():
        file = assets / name
        if not file.is_file() or file.is_symlink() or file.stat().st_size != size:
            raise ValueError("missing or malformed approved asset: " + name)
        data = file.read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError("approved asset hash mismatch: " + name)
        bodies.append(data)
    archive, attestation, signature, pem = bodies
    key = serialization.load_pem_public_key(pem)
    if not isinstance(key, Ed25519PublicKey):
        raise ValueError("approved public key is not Ed25519")
    der = key.public_bytes(serialization.Encoding.DER,
                           serialization.PublicFormat.SubjectPublicKeyInfo)
    if hashlib.sha256(der).hexdigest() != KEY:
        raise ValueError("approved steward public key fingerprint mismatch")
    store = outside / "official-navigation-store"
    store.mkdir()
    install_verified_archive(archive, DIGEST, attestation, signature, pem, store)
    lock = outside / "official-navigation.lock.json"
    lock.write_text(json.dumps({"formatVersion": 1, "releaseId": RELEASE,
                                "manifestSha256": DIGEST}), encoding="utf-8")
    resolved = resolve_release(lock, store)
    if resolved.revision != COMMIT:
        raise ValueError("approved source commit mismatch")
    args = [str(executable), "navigation", "--lock", str(lock),
            "--store", str(store), "--output", "-"]
    first = subprocess.check_output(args, cwd=outside, env=env)
    if first != subprocess.check_output(args, cwd=outside, env=env):
        raise ValueError("official navigation is not deterministic")
    body = json.loads(first)
    schema = json.loads((source_root / "tooling/oee_toolkit/schemas/"
                         "curriculum-navigation-v1.schema.json").read_text(encoding="utf-8"))
    verify_consumer(body, resolved.manifest, schema)
    for field, value in (("navigationVersion", 2), ("wrongField", True)):
        changed = {**body, field: value}
        try:
            verify_consumer(changed, resolved.manifest, schema)
        except (ValueError, ValidationError):
            pass
        else:
            raise AssertionError("consumer accepted incompatible navigation")
    changed = deepcopy(body)
    changed["source"]["manifestSha256"] = "f" * 64
    try:
        verify_consumer(changed, resolved.manifest, schema)
    except ValueError:
        pass
    else:
        raise AssertionError("consumer accepted wrong release")
    return first
