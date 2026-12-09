"""
Unit Tests for DE-FRAYMED ECS
Verifies Entity-Component System, Hebbian Learning, FlyGNN, Councils, and Provenance Receipts.
"""

import unittest
from ecs.core import EntityManager, Entity, SynapsePacket, SynapseBus
from ecs.components import (
    IdentityComponent,
    PsychologicalComponent,
    TraitVectorComponent,
    HebbianMemoryComponent,
    FlyGNNBrainComponent,
    ModelBindingComponent,
    ReceiptLedgerComponent,
)
from ecs.systems import (
    IntentRouterSystem,
    HebbianLearningSystem,
    BabelTranslationSystem,
    FlyGNNNeuromorphicSystem,
    CouncilDeliberationSystem,
    ProvenanceReceiptSystem,
)


class TestDeFraymedECS(unittest.TestCase):

    def setUp(self):
        self.em = EntityManager()

    def test_entity_manager_bitmask_query(self):
        ent = self.em.create_entity()
        self.em.add_component(ent, IdentityComponent(name="TestAgent", slug="test-agent", archetype="Architect"))
        self.em.add_component(ent, ModelBindingComponent())

        # Test query for identity
        matches = self.em.query(IdentityComponent.BITMASK)
        self.assertIn(ent, matches)

        # Test query for composite mask
        both_mask = IdentityComponent.BITMASK | ModelBindingComponent.BITMASK
        self.assertIn(ent, self.em.query(both_mask))

        # Test query for missing component
        self.assertEqual(len(self.em.query(HebbianMemoryComponent.BITMASK)), 0)

    def test_intent_router_system(self):
        router = IntentRouterSystem()
        
        res_studio = router.route_intent("Render a 3D PBR showroom with visemes")
        self.assertEqual(res_studio["target"], "STUDIO")

        res_agency = router.route_intent("Route council intent to agent mesh with ledger verification")
        self.assertEqual(res_agency["target"], "AGENCY")

        res_hybrid = router.route_intent("Dispatch show.json to studio from agency")
        self.assertEqual(res_hybrid["target"], "HYBRID_HANDOFF")

    def test_hebbian_learning_and_babel_prediction(self):
        ent = self.em.create_entity()
        hebb = HebbianMemoryComponent()
        self.em.add_component(ent, hebb)

        learn_sys = HebbianLearningSystem()
        babel_sys = BabelTranslationSystem()

        # Teach initial words
        learn_sys.teach_word(self.em, ent, "fire", "🔥", "move_hand")
        learn_sys.teach_word(self.em, ent, "hand", "✋", "move_hand")
        learn_sys.teach_word(self.em, ent, "rain", "🌧💧", "wet")

        # Initial prediction
        pred = babel_sys.predict(self.em, ent, "fire hand")
        self.assertEqual(pred["best"], "move_hand")
        self.assertGreater(pred["confidence"], 0.8)

        # Teach correction with semantic borrowing: "storm" shares 💧 with "rain"
        learn_sys.teach_word(self.em, ent, "storm", "⛈🌧💧💨", "")
        learn_sys.teach_correction(self.em, ent, "storm", "wet")

        # Predict with borrowed token
        pred_storm = babel_sys.predict(self.em, ent, "storm cloud")
        self.assertEqual(pred_storm["best"], "wet")
        self.assertGreater(pred_storm["confidence"], 0.4)

    def test_flygnn_connectome_step(self):
        ent = self.em.create_entity()
        brain = FlyGNNBrainComponent()
        self.em.add_component(ent, brain)

        fly_sys = FlyGNNNeuromorphicSystem()
        initial_coherence = brain.coherence

        res = fly_sys.step(self.em, ent, "fire")
        self.assertEqual(res["step"], 1)
        self.assertGreaterEqual(res["coherence"], initial_coherence)
        self.assertGreater(res["active_vnc_motor_neurons"], 0)

    def test_council_deliberation(self):
        # Create Ezra
        ezra = self.em.create_entity("ezra")
        self.em.add_component(ezra, IdentityComponent(name="Ezra Morales-Kwan", slug="ezra-morales-kwan", archetype="Architect"))
        self.em.add_component(ezra, PsychologicalComponent(
            genius="Silicon-to-pixel architecture",
            voice="zero-bloat",
            hook="decapped Intel 4004",
            secret="tuning one toggle",
            leak="touching glass",
            contradiction="obsesses over one detail",
            kill_switch="Would this still work if we deleted 80% of it?",
            council_role="Chief Architect"
        ))
        self.em.add_component(ezra, TraitVectorComponent(rigor=96, skepticism=88))

        # Create Dev
        dev = self.em.create_entity("dev")
        self.em.add_component(dev, IdentityComponent(name="Devin 'Dev' Brooks", slug="dev-brooks", archetype="Friction-Hunter"))
        self.em.add_component(dev, PsychologicalComponent(
            genius="Mass-market clarity",
            voice="bus-tested",
            hook="cracked Android at 6%",
            secret="hides difficulty",
            leak="stopwatch counting",
            contradiction="makes things easy for strangers",
            kill_switch="Can a stranger do it in 3s on a moving bus?",
            council_role="Common Appeal"
        ))
        self.em.add_component(dev, TraitVectorComponent(rigor=72, skepticism=72))

        council = CouncilDeliberationSystem()
        delib = council.deliberate(self.em, [ezra, dev], "Deploy new offline neural cache")
        self.assertEqual(len(delib["opinions"]), 2)
        self.assertIn("Ezra Morales-Kwan", delib["opinions"][0]["persona"])
        self.assertIn("KillSwitch Test", delib["opinions"][0]["verdict"])
        self.assertGreater(delib["avg_rigor"], 80.0)

    def test_provenance_receipt_system(self):
        ent = self.em.create_entity()
        ledger = ReceiptLedgerComponent()
        self.em.add_component(ent, ledger)

        prov = ProvenanceReceiptSystem()
        receipt = prov.issue_receipt(self.em, ent, "show_manifest.json", b'{"show": "Nomad Pilot"}', status="SHIP")

        self.assertEqual(receipt.status, "SHIP")
        self.assertEqual(receipt.asset_name, "show_manifest.json")
        self.assertTrue(receipt.sha256)
        self.assertTrue(receipt.signature.startswith("ed25519:"))
        self.assertEqual(len(ledger.receipts), 1)

    def test_synapse_bus(self):
        bus = SynapseBus()
        received = []

        bus.subscribe("EVENT", lambda p: received.append(p))
        pkt = SynapsePacket(source="KAI", destination="VEX", packet_type="EVENT", payload={"action": "CAPTURE_FRAME"})
        bus.send(pkt)
        bus.broadcast(pkt)

        self.assertEqual(len(received), 1)
        self.assertEqual(received[0].payload["action"], "CAPTURE_FRAME")
        flushed = bus.flush()
        self.assertEqual(len(flushed), 1)


if __name__ == "__main__":
    unittest.main()
