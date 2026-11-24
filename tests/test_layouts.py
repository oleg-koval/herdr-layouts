import json
from pathlib import Path
from unittest import TestCase


class Layouts(TestCase):
    def test_layouts_have_unique_nodes_and_keep_the_active_terminal(self):
        for name in ("fielddesk", "shared"):
            with self.subTest(layout=name):
                path = Path(__file__).resolve().parents[1] / name / "layouts" / f"{name}.json"
                layout = json.loads(path.read_text())
                nodes = [layout]
                for node in nodes:
                    nodes.extend(node.get("children", []))
                ids = [node["id"] for node in nodes]
                self.assertEqual(len(ids), len(set(ids)))
                self.assertTrue(any(node.get("content", {}).get("tab") == "active" for node in nodes))
