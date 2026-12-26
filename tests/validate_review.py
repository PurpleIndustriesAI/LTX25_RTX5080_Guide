"""OpenAI assistant: pure metadata verification, no model loading or network."""
import json,re,copy
from pathlib import Path
from decimal import Decimal
root=Path(__file__).resolve().parent.parent
def load(p):return json.loads((root/p).read_text(encoding="utf-8"),parse_float=Decimal)
def verify(d,links,software,bench):
    assert d["source_review_only"] is True
    assert d["hardware"]["host_ram_gb"] is None and d["hardware"]["host_disk_free_gb"] is None
    assert d["hardware"]["desktop_rtx5080_nominal_vram_gb"]==16 and d["hardware"]["desktop_rtx5090_nominal_vram_gb"]==32
    assert len(d["assets"])==13 and len(d["profiles"])==6
    assets={a["id"]:a for a in d["assets"]};assert len(assets)==13
    for a in assets.values():
        assert a["downloaded"] is False and a["source"] in links["sources"]
        assert a["displayed_decimal_gb"]>0 and ".." not in a["path"] and not a["path"].startswith("/")
        assert links["sources"][a["source"]].startswith("https://")
        if a["metadata_status"]=="pinned_publisher_pointer":
            assert re.fullmatch("[0-9a-f]{40}",a["revision"]) and re.fullmatch("[0-9a-f]{64}",a["expected_sha256"])
            assert a["revision"] in links["sources"][a["source"]]
        else:assert a["metadata_status"]=="public_listing_only" and a["expected_sha256"] is None and a["revision"] is None
    assert sum(a["metadata_status"]=="pinned_publisher_pointer" for a in assets.values())==3
    for p in d["profiles"]:
        assert len(p["assets"])==len(set(p["assets"])) and all(x in assets for x in p["assets"])
        assert sum(assets[x]["displayed_decimal_gb"] for x in p["assets"])==p["displayed_total_gb"]
        assert "unverified" in p["status"]
        assert sum(assets[x]["role"].startswith("distilled_dit") for x in p["assets"])==1
        assert sum(assets[x]["role"].startswith("conditioning_encoder") for x in p["assets"])==1
        assert sum(assets[x]["role"].startswith("video_decoder") for x in p["assets"])==1
        assert "audio_vae" in p["assets"] and "upscale" in p["assets"]
    assert assets["int8_dit"]["displayed_decimal_gb"]>16 and assets["nvfp4_dit"]["displayed_decimal_gb"]>16
    assert assets["ud_q2_k_xl"]["displayed_decimal_gb"]<assets["ud_q3_k_xl"]["displayed_decimal_gb"]<assets["ud_q4_k_xl"]["displayed_decimal_gb"]<16
    assert next(p for p in d["profiles"] if p["id"]=="gguf_q2_mixed_experiment")["status"]=="combination_unverified"
    assert software["status"]=="source_review_only"
    assert all(c["source"] in links["sources"] and c["version"] is None and c["commit"] is None and c["package_sha256"] is None for c in software["components"])
    assert bench["status"]=="not_run" and not bench["asset_receipts"]
    assert all(v is None for group in ("hardware","environment","configuration","timings_ms","peak","output") for v in bench[group].values())
    return len(assets),len(d["profiles"]),len(software["components"])
def main():
    d=load("data/ASSET_REVIEW.json");l=load("data/SOURCES.json");s=load("data/SOFTWARE_REVIEW.json");b=load("data/BENCHMARK_TEMPLATE.json")
    a,p,c=verify(d,l,s,b)
    negatives=[]
    for modify in (lambda x:x["assets"][0].update(expected_sha256="fake"),lambda x:x["assets"][0].update(downloaded=True),lambda x:x["profiles"][0].update(displayed_total_gb=0),lambda x:x["hardware"].update(host_ram_gb=64),lambda x:x["profiles"][4].update(status="verified"),lambda x:x["profiles"][0]["assets"].append("made_up")):
        bad=copy.deepcopy(d);modify(bad)
        try:verify(bad,l,s,b)
        except AssertionError:negatives.append(True)
        else:raise AssertionError("accepted contradictory metadata")
    print(f"PASS: {a} asset records, {p} exact decimal disk-profile sums, {c} explicit pending software components, 6 corrupted metadata cases rejected; benchmark remains not_run.")
if __name__=="__main__":main()
