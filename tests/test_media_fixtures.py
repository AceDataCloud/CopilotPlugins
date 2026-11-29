import json
from pathlib import Path
import unittest

from examples.validate_media_fixture import validate_record


ROOT = Path(__file__).resolve().parents[1]


class MediaFixtureTests(unittest.TestCase):
    def test_finished_outputs_follow_each_product_contract(self):
        for service, field in (("veo", "video_url"), ("seedream", "image_url"), ("wan", "video_url")):
            with self.subTest(service=service):
                result = {field: "https://example.test/fixture", "state": "succeeded"}
                response = result if service == "wan" else {"data": [result]}
                record = {"id": "original", "response": {"success": True, **response}}
                self.assertEqual(validate_record(service, "original", record)["media_count"], 1)

    def test_seedream_accepts_documented_direct_single_result(self):
        record = {
            "task_id": "original",
            "success": True,
            "data": {"status": "succeeded", "image_url": "https://example.test/fixture.png"},
        }
        self.assertEqual(validate_record("seedream", "original", record)["media_count"], 1)

    def test_pending_failed_mismatched_and_untrusted_links_are_rejected(self):
        base = {"success": True, "task_id": "original", "video_url": "https://example.test/video"}
        for extra in ({"state": "pending"}, {"success": False}, {"task_id": "other"},
                      {"video_url": "http://example.test/video"}):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                validate_record("wan", "original", {"id": "original", "response": {**base, **extra}})

    def test_candidate_tools_limit_media_and_search_to_review_boundaries(self):
        services = {row["id"]: row for row in json.loads((ROOT / "catalog.json").read_text())["services"]}
        for name in ("veo", "seedream", "wan"):
            self.assertEqual(services[name]["tools"], [services[name]["inspect_tool"], services[name]["query_tool"]])
            self.assertEqual(services[name]["api_paths"], [f"/{name}/tasks"])
        self.assertEqual(services["serp"]["tools"], ["serp_list_search_types", "serp_google_search"])
        self.assertIn("explicit approval", services["serp"]["developer_workflow"]["instructions"])
