import unittest
import importlib.util
from dagster_jev import semantic_asset_check

@unittest.skipUnless(importlib.util.find_spec("dagster"),"Dagster required")
class Contract(unittest.TestCase):
    def test_blank_metadata_key_is_configuration_error(self):
        with self.assertRaisesRegex(ValueError,"Metadata key required"):
            semantic_asset_check("data",question="Synthetic",text_metadata_key=" ")
