"""A stand-in for the nonprofit's matching service. replace with a real service in later."""

import json
from pathlib import Path


FIXTURE_PATH = Path(__file__).parent / "fixtures" / "volunteer_demo.json"


def load_demo_data() -> dict:
    return json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))


def recommend_volunteers(project_id: str, data: dict) -> dict:
    project = data["projects"].get(project_id)
    if project is None:
        return {"error": "project_not_found", "project_id": project_id}

    required = project["required_hours_per_week"]
    project_ref = f"#/projects/{project_id}"
    required_ref = f"{project_ref}/required_hours_per_week"
    candidates = []
    excluded = []
    for volunteer_id, volunteer in data["volunteers"].items():
        record_ref = f"#/volunteers/{volunteer_id}"
        available = volunteer["hours_per_week"]
        identity = {"volunteer_id": volunteer_id, "name": volunteer["name"]}
        if available < required:
            excluded.append({
                **identity,
                "reason": f"{available} hours available, {required} required",
                "hours_per_week": available,
                "required_hours_per_week": required,
                "evidence": {
                    "hours_per_week": f"{record_ref}/hours_per_week",
                    "required_hours_per_week": required_ref,
                },
            })
            continue

        score = project["sample_scores"].get(volunteer_id)
        evidence = {
            field: f"{record_ref}/{field}"
            for field in ("skills", "skill_status", "hours_per_week")
        }
        if score is not None:
            evidence["score"] = f"{project_ref}/sample_scores/{volunteer_id}"
        candidates.append({
            **identity,
            "skills": volunteer["skills"],
            "skill_status": volunteer["skill_status"],
            "hours_per_week": available,
            "score": score,
            "evidence": evidence,
        })

    candidates.sort(key=lambda row: (
        row["score"] is None, -(row["score"] or 0), row["volunteer_id"]
    ))
    return {
        "project_id": project_id,
        "eligibility_checks": ["weekly_availability"],
        "required_hours_per_week": required,
        "evidence": {"required_hours_per_week": required_ref},
        "scoring": {"source": "synthetic_fixture", "rule_version": None, "breakdown": None},
        "candidates": candidates,
        "excluded": excluded,
    }
