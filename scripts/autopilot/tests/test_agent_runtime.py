import unittest
from unittest.mock import patch
from scripts.autopilot import agent_runtime

class AgentRuntimeTests(unittest.TestCase):
    def test_disabled_by_default(self):
        with patch.dict("os.environ",{},clear=True):
            self.assertEqual(agent_runtime.invoke_agent("catalog-aeo","Write copy",{})["status"],"disabled")
    def test_missing_key_is_safe(self):
        with patch.dict("os.environ",{"AI_RUN_ENABLED":"true"},clear=True):
            self.assertEqual(agent_runtime.invoke_agent("catalog-aeo","Write copy",{})["status"],"missing_provider_key")
    def test_unknown_agent_is_rejected(self):
        self.assertEqual(agent_runtime.invoke_agent("made-up","x",{})["status"],"unsupported_agent")
if __name__=="__main__": unittest.main()
