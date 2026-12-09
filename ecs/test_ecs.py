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
    MicroEmotionComponent,
    EmpatheticGroundingComponent,
    ObsidianVaultComponent,
    RadarWobbleComponent,
)
from ecs.systems import (
    IntentRouterSystem,
    HebbianLearningSystem,
    BabelTranslationSystem,
    FlyGNNNeuromorphicSystem,
    CouncilDeliberationSystem,
    ProvenanceReceiptSystem,
    MicroEmotionalDetectionSystem,
    EmpatheticContinuitySystem,
    ObsidianVaultLedgerSystem,
    RadarWobbleSystem,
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

    def test_micro_emotional_detection(self):
        ent = self.em.create_entity()
        emo = MicroEmotionComponent()
        self.em.add_component(ent, emo)

        detector = MicroEmotionalDetectionSystem()

        # 1. Pure Joy detection
        res_joy = detector.detect(self.em, ent, "I am so happy, excited, and joyful today! 😊")
        self.assertEqual(res_joy["primary"], "joy")
        self.assertGreater(res_joy["confidence"], 0.4)
        self.assertGreater(res_joy["sentiment"], 0.3)
        self.assertGreater(res_joy["intensity"], 0.2)
        self.assertFalse(res_joy["sarcasm"])

        # 2. Negation Inversion: "not happy" -> sadness
        res_neg = detector.detect(self.em, ent, "I am not happy, really disappointed and down")
        self.assertEqual(res_neg["primary"], "sadness")

        # 3. Sarcasm detection: "yeah right, just wonderful"
        res_sarcasm = detector.detect(self.em, ent, "Yeah right, just wonderful news")
        self.assertTrue(res_sarcasm["sarcasm"])
        self.assertGreater(res_sarcasm["scores"]["surprise"], 1.0)

        # 4. ALL-CAPS and punctuation intensity boost
        res_caps = detector.detect(self.em, ent, "I AM LIVID AND EXTREMELY FURIOUS!!!")
        self.assertEqual(res_caps["primary"], "anger")
        self.assertGreater(res_caps["intensity"], 0.6)

    def test_empathetic_grounding_and_continuity(self):
        ent = self.em.create_entity()
        emo = MicroEmotionComponent()
        grounding = EmpatheticGroundingComponent()
        self.em.add_component(ent, emo)
        self.em.add_component(ent, grounding)

        detector = MicroEmotionalDetectionSystem()
        empathy = EmpatheticContinuitySystem()

        # Step 1: Intense anxiety spike triggers box breathing
        detector.detect(self.em, ent, "I AM SO ANXIOUS AND STRESSED AND OVERTHINKING THE DEADLINE!!!")
        res1 = empathy.generate_response(self.em, ent, "I AM SO ANXIOUS AND STRESSED AND OVERTHINKING THE DEADLINE!!!")
        self.assertTrue(res1["grounding_triggered"])
        self.assertIn("box breathing", res1["response"])
        self.assertEqual(grounding.active_technique, "box_breathing")

        # Step 1b: Intense fear spike triggers frame rewind
        detector.detect(self.em, ent, "I AM TERRIFIED AND SCARED OF THE SHIPMENT FAILING!!!")
        res_fear = empathy.generate_response(self.em, ent, "I AM TERRIFIED AND SCARED OF THE SHIPMENT FAILING!!!")
        self.assertTrue(res_fear["grounding_triggered"])
        self.assertIn("rewind one frame", res_fear["response"])
        self.assertEqual(grounding.active_technique, "frame_rewind")

        # Step 2: Next turn, user follows up with calmer reflection
        detector.detect(self.em, ent, "Now I am reflecting on the architecture proposal")
        res2 = empathy.generate_response(self.em, ent, "Now I am reflecting on the architecture proposal")
        # Should bridge continuity thread from prior trigger
        self.assertIn("Earlier you mentioned", res2["response"])
        self.assertIn(res_fear["current_trigger"], res2["response"])

    def test_obsidian_vault_ledger(self):
        ent = self.em.create_entity()
        emo = MicroEmotionComponent()
        vault = ObsidianVaultComponent()
        ledger = ReceiptLedgerComponent()
        ident = IdentityComponent(name="TestAgent", slug="test-agent", archetype="Architect", did="did:nomad:test-001")
        self.em.add_component(ent, emo)
        self.em.add_component(ent, vault)
        self.em.add_component(ent, ledger)
        self.em.add_component(ent, ident)

        detector = MicroEmotionalDetectionSystem()
        detector.detect(self.em, ent, "I am truly grateful and delighted with these findings")

        receipt_sys = ProvenanceReceiptSystem()
        vault_sys = ObsidianVaultLedgerSystem()

        dialogue = [
            {"role": "user", "time": "12:00:00", "text": "I am truly grateful and delighted with these findings", "result": emo.__dict__},
            {"role": "assistant", "time": "12:00:02", "text": "I am glad to hear that clarity has been reached.", "result": None}
        ]

        note = vault_sys.record_note(self.em, ent, "Clarity Session", dialogue, receipt_system=receipt_sys)
        self.assertIn("model: obsidian-micro v1.0 • micro-ollama", note.markdown_content)
        self.assertIn("fingerprint: did:nomad:test-001", note.markdown_content)
        self.assertIn("primary_emotion: joy", note.markdown_content)
        self.assertTrue(note.receipt_hash)
        self.assertEqual(len(vault.notes), 1)
        self.assertEqual(len(ledger.receipts), 1)

    def test_radar_wobble_animation(self):
        ent = self.em.create_entity()
        emo = MicroEmotionComponent()
        radar = RadarWobbleComponent()
        self.em.add_component(ent, emo)
        self.em.add_component(ent, radar)

        detector = MicroEmotionalDetectionSystem()
        detector.detect(self.em, ent, "I am joyful and full of love! 😊")

        radar_sys = RadarWobbleSystem()
        wobble_res = radar_sys.update_wobble(self.em, ent, timestamp=100.0)

        self.assertEqual(len(wobble_res["wobble_offsets"]), 7)
        self.assertEqual(wobble_res["primary_color"], "#eaff8a") # Joy color
        self.assertGreater(radar.smoothed_scores["joy"], 0.14)

    def test_emotional_modulation_of_hebbian_and_flygnn(self):
        ent = self.em.create_entity()
        hebb = HebbianMemoryComponent()
        brain = FlyGNNBrainComponent()
        emo = MicroEmotionComponent()
        self.em.add_component(ent, hebb)
        self.em.add_component(ent, brain)
        self.em.add_component(ent, emo)

        detector = MicroEmotionalDetectionSystem()
        learn_sys = HebbianLearningSystem()
        fly_sys = FlyGNNNeuromorphicSystem()

        # Step 1: Detect high-intensity emotion
        detector.detect(self.em, ent, "I AM THRILLED AND OVERJOYED BY THIS SUCCESS!!!")
        self.assertGreater(emo.intensity, 0.4)

        # Step 2: Hebbian learning with emotional intensity boost
        learn_sys.teach_word(self.em, ent, "victory", "🏆", "celebrate")
        learn_sys.teach_word(self.em, ent, "victory", "🏆", "celebrate")
        weight_with_emotion = hebb.weights[("victory", "T1")]["celebrate"]
        # Increment with boost (0.025 * (1 + intensity)) > base 0.025
        self.assertGreater(weight_with_emotion, 1.025)

        # Step 3: Neuromorphic stepping with emotional modulation
        res_fly = fly_sys.step(self.em, ent, "victory")
        mb_offset = brain.neuropil_offsets["MB"]
        # Mushroom body associative memory neurons received emotional boost (+0.15 for joy)
        self.assertGreater(brain.activations[mb_offset], 0.20)


if __name__ == "__main__":
    unittest.main()
