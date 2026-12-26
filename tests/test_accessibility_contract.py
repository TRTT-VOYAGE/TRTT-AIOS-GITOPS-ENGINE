import pathlib
import unittest

HTML = (pathlib.Path(__file__).parents[1] / "index.html").read_text(encoding="utf-8")


class CanvasAccessibilityContractTests(unittest.TestCase):
    def test_viewport_keeps_user_zoom_available(self):
        viewport = next(line for line in HTML.splitlines() if 'name="viewport"' in line)
        self.assertNotIn("user-scalable=no", viewport)
        self.assertNotIn("maximum-scale=1", viewport)

    def test_bloom_action_is_a_labeled_native_button(self):
        self.assertIn('<button id="tap" type="button" aria-label="Add more flowers and falling petals">', HTML)
        self.assertIn("document.getElementById('tap').addEventListener('click',burst)", HTML)

    def test_decorative_canvas_is_hidden_from_assistive_technology(self):
        self.assertIn('<canvas id="c" aria-hidden="true"></canvas>', HTML)

    def test_reduced_motion_uses_a_static_render(self):
        self.assertIn("prefers-reduced-motion: reduce", HTML)
        self.assertIn("if (!reduceMotion) requestAnimationFrame(loop)", HTML)
        self.assertIn("if (reduceMotion) loop()", HTML)

    def test_button_has_visible_keyboard_focus(self):
        self.assertIn("#tap:focus-visible", HTML)
        self.assertIn("outline:3px solid #fff", HTML)


if __name__ == "__main__":
    unittest.main()
