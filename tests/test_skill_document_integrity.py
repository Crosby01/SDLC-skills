import unittest

from scripts.validate_skill_documents import validate_skill_pair


class SkillDocumentIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.manifest = {"skill_id": "example-skill", "version": "1.2.3"}
        self.document = (
            "# Skill: Example\n"
            "- **Skill ID:** `example-skill`\n"
            "- **Version:** `1.2.3`\n"
        )

    def test_matching_manifest_and_document_pass(self):
        self.assertEqual(validate_skill_pair(self.manifest, self.document), [])

    def test_skill_id_mismatch_fails(self):
        errors = validate_skill_pair(
            self.manifest, self.document.replace("example-skill", "different-skill")
        )
        self.assertTrue(any("skill_id" in error and "does not match" in error for error in errors))

    def test_version_mismatch_fails(self):
        errors = validate_skill_pair(self.manifest, self.document.replace("1.2.3", "1.2.4"))
        self.assertTrue(any("version" in error and "does not match" in error for error in errors))

    def test_missing_markers_fail(self):
        errors = validate_skill_pair(self.manifest, "# Skill: Example\n")
        self.assertEqual(len(errors), 2)
        self.assertTrue(all("exactly one" in error for error in errors))

    def test_duplicate_marker_fails(self):
        duplicated = self.document + "- **Version:** `1.2.3`\n"
        errors = validate_skill_pair(self.manifest, duplicated)
        self.assertTrue(any("exactly one `version` marker" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
