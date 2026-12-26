"""The alive effects in site/styles/site.css: each registered property exists, the pointer light turns on only where a
pointer can hover, no later shorthand erases the glow image, and reduced motion switches the loops off. The list focus,
the card edge light, the page fade and the reading line follow the same rules."""
import re
import unittest

import context

CSS = (context.REPO_ROOT / "site" / "styles" / "site.css").read_text()
REGISTERED = ("--glow", "--gx", "--gy", "--hx", "--hy", "--turn")
GLOW_SURFACES = (".btn-primary", ".btn-outline", ".card")
HOVER_MEDIA = "@media (hover: hover) and (pointer: fine)"
REDUCED_MEDIA = "@media (prefers-reduced-motion: reduce)"
MOTION_OK_MEDIA = "@media (prefers-reduced-motion: no-preference)"
SCROLL_TIMELINE_SUPPORTS = "@supports (animation-timeline: scroll())"
READING_LINE = "body:has(.page-meta) .site-header::before"


def media_block(css: str, header: str) -> str:
    """The text of the first block that opens with the media query header, up to its closing brace in column 0."""
    start = css.index(header)
    return css[start : css.index("\n}\n", start)]


def rule_body(css: str, selector: str) -> str:
    match = re.search(rf"(?m)^{re.escape(selector)} \{{([^}}]*)\}}", css)
    return match.group(1) if match else ""


class TestMediaBlock(unittest.TestCase):
    def test_returns_the_block_that_follows_the_header(self):
        css = "@media (a) {\n  x { y: z; }\n}\nrest { }\n"
        self.assertIn("x { y: z; }", media_block(css, "@media (a)"))
        self.assertNotIn("rest", media_block(css, "@media (a)"))


class TestAliveCss(unittest.TestCase):
    def test_each_animated_custom_property_is_registered(self):
        for name in REGISTERED:
            self.assertIn(f"@property {name} {{", CSS)

    def test_the_pointer_light_turns_on_only_inside_the_hover_media_query(self):
        outside = CSS.replace(media_block(CSS, HOVER_MEDIA), "")
        self.assertNotIn("--glow: 1", outside)
        self.assertIn("--glow: 1", media_block(CSS, HOVER_MEDIA))

    def test_no_shorthand_background_erases_the_glow_image(self):
        for selector in GLOW_SURFACES:
            self.assertNotRegex(rule_body(CSS, selector), r"(?m)^\s*background:")

    def test_reduced_motion_hides_the_edge_light_and_the_lit_dots(self):
        block = media_block(CSS, REDUCED_MEDIA)
        self.assertIn(".btn-sheen::after", block)
        self.assertIn(".hero-lit", block)


class TestListFocus(unittest.TestCase):
    def test_the_other_rows_dim_only_where_a_pointer_can_hover(self):
        outside = CSS.replace(media_block(CSS, HOVER_MEDIA), "")
        self.assertNotIn(".post-list:has(", outside)
        self.assertIn(".post-list:has(.post-row:hover)", media_block(CSS, HOVER_MEDIA))

    def test_a_row_that_waits_for_its_reveal_stays_hidden(self):
        self.assertIn('.post-row:not(:hover, [data-reveal="pending"])', media_block(CSS, HOVER_MEDIA))


class TestCardEdgeLight(unittest.TestCase):
    def test_the_edge_reads_the_pointer_position_of_its_card(self):
        body = rule_body(media_block(CSS, HOVER_MEDIA), "  .lift::after")
        self.assertIn("--gx: inherit;", body)
        self.assertIn("--gy: inherit;", body)
        self.assertIn("at var(--gx) var(--gy)", body)

    def test_reduced_motion_shows_the_full_edge(self):
        self.assertIn("mask-image: none", rule_body(media_block(CSS, REDUCED_MEDIA), "  .lift::after"))


class TestPageFade(unittest.TestCase):
    def test_pages_fade_only_when_the_visitor_allows_motion(self):
        self.assertEqual(CSS.count("@view-transition"), 1)
        self.assertIn("@view-transition { navigation: auto; }", media_block(CSS, MOTION_OK_MEDIA))

    def test_the_header_holds_still_through_a_page_change(self):
        self.assertIn("view-transition-name: site-header;", rule_body(CSS, ".site-header"))


class TestReadingLine(unittest.TestCase):
    def test_the_line_shows_only_where_scroll_timelines_work(self):
        outside = CSS.replace(media_block(CSS, SCROLL_TIMELINE_SUPPORTS), "")
        self.assertNotIn("animation-timeline", outside)
        self.assertIn("animation-timeline: scroll(root);", media_block(CSS, SCROLL_TIMELINE_SUPPORTS))

    def test_the_line_grows_by_transform_only(self):
        line = rule_body(media_block(CSS, SCROLL_TIMELINE_SUPPORTS), f"  {READING_LINE}")
        self.assertIn("transform: scaleX(0);", line)
        keyframes = media_block(CSS, "@keyframes read")
        self.assertIn("transform: none;", keyframes)
        self.assertNotRegex(keyframes, r"\b(?:width|left|right|inset):")

    def test_reduced_motion_and_print_hide_the_line(self):
        self.assertIn(READING_LINE, media_block(CSS, REDUCED_MEDIA))
        self.assertIn(READING_LINE, media_block(CSS, "@media print"))


if __name__ == "__main__":
    unittest.main()
