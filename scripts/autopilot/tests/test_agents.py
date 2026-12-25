import unittest
from scripts.autopilot.agents import route_event, score_real_estate_lead, critic_scan, merchandiser_draft, AGENTS

class AgentTests(unittest.TestCase):
    def test_eleven_agents_registered(self):
        self.assertEqual(len(AGENTS),11)
    def test_router(self):
        self.assertEqual(route_event({"type":"shopify.order"})["route"],["shopify-support-cart"])
        self.assertEqual(route_event({"type":"shopify_order"})["route"],["shopify-support-cart"])
        self.assertEqual(route_event({"type":"real_estate_lead"})["route"],["re-speed-to-lead","re-viewing-crm"])
    def test_lead_score_requires_consent_for_highest_score(self):
        r=score_real_estate_lead({"budget":100000,"preferred_area":"Kampala","timeline":"soon","property_type":"flat","contact_consent":False})
        self.assertEqual(r["lead_score"],80)
        self.assertFalse(r["consent_verified"])
    def test_critic_blocks_external_action(self):
        r=critic_scan("clean message", "publish")
        self.assertEqual(r["decision"],"BLOCK")
    def test_merchandiser_never_publishes(self):
        self.assertEqual(merchandiser_draft({"title":"Desk"} )["publish_status"],"DRAFT")

if __name__ == "__main__": unittest.main()
