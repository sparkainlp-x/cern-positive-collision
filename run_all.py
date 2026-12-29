# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import audit
import audit_v2
import test_collision

if __name__ == "__main__":
    for name, seed in [("A", 20261229), ("B", 20261230)]:
        res = audit.run(seed)
        passed = sum(1 for v in res.values() if v[0])
        print(f"set {name}: {passed}/{len(res)}")
        for k, (ok, val) in res.items():
            print(f"  {k} {'PASS' if ok else 'FAIL kept'}: {val}")
    for name, seed in [("C", 20270101), ("D", 20270102)]:
        res = audit_v2.run(seed)
        passed = sum(1 for v in res.values() if v[0])
        print(f"V2 set {name}: {passed}/{len(res)}")
        for k, (ok, val) in res.items():
            print(f"  {k} {'PASS' if ok else 'FAIL kept'}: {val}")
    tests = [v for k, v in vars(test_collision).items() if k.startswith("test_")]
    for t in tests:
        t()
    print(f"tests: {len(tests)}/{len(tests)} PASS")
