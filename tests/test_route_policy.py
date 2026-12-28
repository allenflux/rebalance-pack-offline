import asyncio
import importlib.util
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from aiohttp import web


class RoutePolicy(unittest.TestCase):
    def test_disabled_route_does_not_read_or_dispatch(self):
        app = web.Application()
        fake = SimpleNamespace(PromptServer=SimpleNamespace(instance=SimpleNamespace(app=app)))
        path = Path(__file__).resolve().parents[1] / "omni_nodes.py"
        spec = importlib.util.spec_from_file_location("offline_omni", path)
        module = importlib.util.module_from_spec(spec)
        with patch.dict("sys.modules", {"server": fake}):
            spec.loader.exec_module(module)
            module._register_omni_build_route()
        routes = [route for route in app.router.routes()
                  if route.resource.canonical == "/rebalance_pack/omni_build"]
        self.assertEqual(len(routes), 1)
        request = Mock()
        with patch.object(module, "_call_openrouter") as dispatch:
            response = asyncio.run(routes[0].handler(request))
        self.assertEqual(response.status, 403)
        request.json.assert_not_called()
        dispatch.assert_not_called()
