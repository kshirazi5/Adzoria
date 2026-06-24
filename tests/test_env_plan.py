from adzoria_envops.env_plan import render_plan


def test_render_plan_includes_environment_branches():
    manifest = {
        "environments": {
            "dev": {
                "branch": "dev",
                "backend_id": "dev-backend",
                "data_policy": "synthetic",
                "promoted_from": "feature branches",
            },
            "staging": {
                "branch": "staging",
                "backend_id": "stage-backend",
                "data_policy": "anonymized",
                "promoted_from": "dev",
            },
            "prod": {
                "branch": "main",
                "backend_id": "prod-backend",
                "data_policy": "live",
                "promoted_from": "staging",
            },
        }
    }
    plan = render_plan(manifest)
    assert "DEV" in plan
    assert "branch: staging" in plan
    assert "backend: prod-backend" in plan
