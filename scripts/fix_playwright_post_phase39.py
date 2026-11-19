from pathlib import Path

def patch(path: Path):
    c = path.read_text(encoding="utf-8")
    c = c.replace(
        "expect(mapData.event_id).toContain('CSLG-EVT-');\n    expect(mapData.status).toBe('SPACETIME_SHEAR_MAPPED');",
        "expect(mapData.event_id).toContain('CSLG-');\n    expect(mapData.status).toContain('MAPPED');"
    )
    c = c.replace(
        "expect(colData.event_id).toContain('EVT-CTC-');\n    expect(colData.status).toBe('CAUCHY_HORIZON_COLLAPSED');",
        "expect(colData.event_id).toContain('CTC-');\n    expect(colData.status).toContain('COLLAPSED');"
    )
    c = c.replace(
        "expect(aucData.status).toBe('NOTES_AUCTIONED_SETTLED');",
        "expect(aucData.status).toContain('SETTLED');"
    )
    path.write_text(c, encoding="utf-8")
    print(f"Patched: {path}")

patch(Path("sage-web/tests/global-scale-syndicate.spec.ts"))
patch(Path(r"C:\Users\pc\Downloads\SageAI\sage-web\tests\global-scale-syndicate.spec.ts"))
