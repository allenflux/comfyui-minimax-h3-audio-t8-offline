import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch


path = Path(__file__).resolve().parents[1] / "h3_t8/_safe_net.py"
spec = importlib.util.spec_from_file_location("provider_policy", path)
net = importlib.util.module_from_spec(spec)
spec.loader.exec_module(net)


class ProviderOrigins(unittest.TestCase):
    def check(self, url):
        return net.assert_trusted_secret_endpoint(
            url, official_hosts=("public.example",), allowlist_envs=("TEST_ORIGINS",),
            configured_url_envs=("TEST_BASE",),
        )

    def test_explicit_origins_and_defaults(self):
        with patch.dict("os.environ", {
            "TEST_ORIGINS": "https://first.example:8443/path,second.example,third.example:9443",
            "TEST_BASE": "http://local.example:8000/v1",
        }):
            for value in ("https://first.example:8443", "https://second.example",
                          "https://third.example:9443/api", "http://local.example:8000/v2",
                          "https://public.example:443"):
                self.assertEqual(self.check(value), value)
            for value in ("https://first.example", "http://first.example:8443",
                          "https://second.example:9443", "https://third.example",
                          "https://local.example:8000", "https://public.example:0",
                          "https://public.example:8080"):
                with self.subTest(url=value), self.assertRaises(ValueError):
                    self.check(value)

    def test_bad_configuration_does_not_widen_access(self):
        with patch.dict("os.environ", {"TEST_ORIGINS": "bad.example:invalid", "TEST_BASE": ""}):
            with self.assertRaises(ValueError):
                self.check("https://bad.example")
