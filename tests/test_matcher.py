import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from matcher import load_config, match_message, normalize_text


class TestDiscordFutbolMatcher(unittest.TestCase):
    def setUp(self) -> None:
        self.cfg = load_config()

    def test_snowflake_digits_do_not_trigger_3_and_1(self) -> None:
        msg = "Hola <@319999999999> mira <t:1733111111:R> https://youtu.be/abc31"
        self.assertIsNone(match_message(msg, self.cfg))

    def test_3_and_1_real_match_triggers_quintero(self) -> None:
        res_912 = match_message("El 9/12 en el Bernabeu", self.cfg)
        self.assertIsNotNone(res_912)
        self.assertEqual(res_912.rule_id, "nueve_doce")  # type: ignore[union-attr]
        res1 = match_message("Salieron 3 a 1 en Madrid", self.cfg)
        self.assertIsNotNone(res1)
        self.assertEqual(res1.rule_id, "tres_uno_quintero")  # type: ignore[union-attr]
        res2 = match_message("Termino 3-1 papá", self.cfg)
        self.assertIsNotNone(res2)
        self.assertEqual(res2.rule_id, "tres_uno_quintero")  # type: ignore[union-attr]

    def test_cobra_and_davo_triggers(self) -> None:
        cobra = match_message("che lo viste a la cobra?", self.cfg)
        self.assertEqual(cobra.reply, "le pegó")  # type: ignore[union-attr]
        davo = match_message("davooo prendió stream", self.cfg)
        self.assertEqual(davo.reply, "MASTANTUONOOOOOOOOOOOO")  # type: ignore[union-attr]

    def test_maradona_and_messi_personas(self) -> None:
        m = match_message("Grande Diego Maradona!", self.cfg)
        self.assertEqual(m.persona_key, "maradona")  # type: ignore[union-attr]
        l = match_message("Andá pa allá bobo!", self.cfg)
        self.assertEqual(l.persona_key, "messi")  # type: ignore[union-attr]
        self.assertEqual(normalize_text("¡QUÉ MIRÁS!"), "¡que miras!")


if __name__ == "__main__":
    unittest.main()
