import base64
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import convert


class SourceDateTests(unittest.TestCase):
    def note_metadata(self, directory, frontmatter):
        with tempfile.TemporaryDirectory() as root:
            post = Path(root) / directory
            post.mkdir()
            (post / "post.Rmd").write_text(
                f"---\ntitle: Fixture\n{frontmatter}---\n\nBody.\n", encoding="utf-8"
            )
            slug, note = convert.build_note(post)
            meta, _ = convert.split_frontmatter(note)
            return slug, meta

    def test_new_tab_links_require_explicit_opt_in(self):
        for flag, enabled in (("", False), ("false", False), ('"true"', False), ("true", True)):
            with self.subTest(flag=flag):
                fields = f"open_links_in_new_tab: {flag}\n" if flag else ""
                _, meta = self.note_metadata("2022-01-03-example", fields)
                self.assertEqual(meta.get("open_links_in_new_tab"), True if enabled else None)

    def test_frontmatter_date_override_keeps_slug_and_original_url(self):
        directory = "2026-11-12-retention-break-even"
        slug, meta = self.note_metadata(
            directory, "date: 2026-11-13\nuse_frontmatter_date: true\n"
        )
        self.assertEqual(slug, "retention-break-even")
        self.assertEqual(meta["date"], "2026-11-13")
        self.assertEqual(meta["original"], f"{convert.BLOG_BASE_URL}{directory}/")

    def test_directory_date_wins_without_a_boolean_opt_in(self):
        for flag in ("", "use_frontmatter_date: false\n", 'use_frontmatter_date: "true"\n'):
            with self.subTest(flag=flag):
                _, meta = self.note_metadata("2026-11-12-post", "date: 2026-11-13\n" + flag)
                self.assertEqual(meta["date"], "2026-11-12")

    def test_undated_directory_retains_frontmatter_fallback(self):
        for fields, expected in (('date: "Nov. 13, 2026"\n', "Nov. 13, 2026"), ("", "")):
            with self.subTest(fields=fields):
                _, meta = self.note_metadata("undated-post", fields)
                self.assertEqual(meta["date"], expected)

    def test_opt_in_requires_an_iso_calendar_date(self):
        for fields in ("", 'date: "2026-02-30"\n', 'date: "20261113"\n',
                       "date: 2026-11-13T12:00:00Z\n"):
            with self.subTest(fields=fields):
                with self.assertRaisesRegex(ValueError, "2026-11-12-post.*YYYY-MM-DD"):
                    self.note_metadata("2026-11-12-post", "use_frontmatter_date: true\n" + fields)


class AssetFilenameTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.assets = self.root / "outputs"

    def tearDown(self):
        self.temp.cleanup()

    def test_html_heading_does_not_swallow_next_chunk(self):
        body = "<h3>Women</h3>\n\n```{r}\nx\n```\n\n<h3>Men</h3>\n```{r}\ny\n```"
        result = convert.convert_body(body, self.root, self.assets, "post", [])
        self.assertEqual(result, "<h3>Women</h3>\n\n```r\nx\n```\n\n<h3>Men</h3>\n\n```r\ny\n```")

    def test_multiline_linked_images_keep_links_and_use_the_copied_asset(self):
        (self.root / "chart.png").write_bytes(b"chart")
        for href, expected in (("./chart.png", "./post/chart.png"),
                               ("https://example.com/demo/", "https://example.com/demo/")):
            with self.subTest(href=href):
                body = (f'<div>\n  <a href="{href}" target="_blank">\n'
                        '    <img\n      src="chart.png" alt="Preview" />\n  </a>\n</div>')
                result = convert.convert_body(body, self.root, self.assets, "post", [])
                self.assertIn(f'<a href="{expected}" target="_blank">![Preview](./post/chart.png)</a>', result)

    def test_exact_filename_takes_precedence_over_casefold_matches(self):
        first = self.root / "Chart.PNG"
        second = self.root / "chart.png"
        first.write_bytes(b"first image")
        second.write_bytes(b"second image")
        # Linux has two real files. On Windows supply both directory entries
        # explicitly to exercise the same exact-match precedence.
        with patch.object(Path, "iterdir", return_value=iter([second, first])):
            self.assertEqual(convert.resolve_asset_source(first).name, "Chart.PNG")

    def test_unique_casefold_fallback_copies_markdown_and_raw_html_images(self):
        (self.root / "Capture1.PNG").write_bytes(b"committed image")
        body = '![Markdown](./Capture1.png)\n<img src="./Capture1.png" alt="HTML">'
        warnings = []
        result = convert.convert_body(body, self.root, self.assets, "post", warnings)
        self.assertIn('![Markdown](./post/Capture1.png)', result)
        self.assertIn('![HTML](./post/Capture1.png)', result)
        self.assertEqual((self.assets / "Capture1.png").read_bytes(), b"committed image")
        self.assertEqual([p.name for p in self.assets.iterdir()], ["Capture1.png"])
        self.assertEqual(warnings, [])

    def test_ambiguous_casefold_fallback_fails_without_copying(self):
        first = self.root / "Chart.PNG"
        second = self.root / "chart.png"
        first.write_bytes(b"first image")
        second.write_bytes(b"second image")
        entries = [p.name for p in self.root.iterdir()]
        if sys.platform.startswith("linux"):
            self.assertIn("Chart.PNG", entries)
            self.assertIn("chart.png", entries)
        if "Chart.PNG" in entries and "chart.png" in entries:
            # A case-sensitive Linux checkout exercises the real ambiguity.
            with self.assertRaisesRegex(ValueError, "Ambiguous local asset.*CHART.PNG.*Chart.PNG.*chart.png"):
                convert.convert_body('![Chart](./CHART.PNG)', self.root, self.assets, "post", [])
        else:
            # Windows cannot store both names; emulate its directory inventory
            # without skipping the ambiguity behavior test.
            with patch.object(Path, "iterdir", return_value=iter([first, second])):
                with self.assertRaisesRegex(ValueError, "Ambiguous local asset.*CHART.PNG.*Chart.PNG.*chart.png"):
                    convert.convert_body('![Chart](./CHART.PNG)', self.root, self.assets, "post", [])
        self.assertFalse(self.assets.exists())

    def test_missing_reference_keeps_warning_and_does_not_search_other_directories(self):
        (self.root / "Elsewhere.PNG").write_bytes(b"not in requested parent")
        body = '![Missing](./missing.png)\n<img src="nested/Elsewhere.png" alt="Other">'
        warnings = []
        result = convert.convert_body(body, self.root, self.assets, "post", warnings)
        self.assertEqual(result, body)
        self.assertEqual(warnings, ["post: missing image ./missing.png",
                                    "post: missing image nested/Elsewhere.png"])
        self.assertFalse(self.assets.exists())


class EmbeddedFigureTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    @staticmethod
    def data_uri(data=b"embedded chart"):
        payload = base64.b64encode(data).decode("ascii")
        return f"data:image/png;base64,{payload}"

    def test_extracts_only_embedded_images_inside_knitr_figure(self):
        uri = self.data_uri()
        html = (
            f'<article><p><img src="{uri}" alt="ordinary"></p>'
            '<pre>plot(1)</pre>'
            f'<div class="figure"><img src="{uri}" '
            'aria-label="Generated chart"></div></article>'
        )
        (self.root / "post.html").write_text(html, encoding="utf-8")

        figures = convert.extract_generated_figures(self.root, "post")

        self.assertEqual(figures, [("plot(1)", uri, "Generated chart")])

    def test_decodes_and_injects_embedded_figure_after_matching_code(self):
        image = b"embedded chart bytes"
        uri = self.data_uri(image)
        asset_dir = self.root / "assets"
        body = "Before\n\n```r\nplot(1)\n```\n\nAfter"

        result = convert.inject_figures(
            body,
            [("plot(1)", uri, "Generated chart")],
            self.root,
            asset_dir,
            "post",
            [],
        )

        expected = "![Generated chart](./post/generated-figure-01.png)"
        self.assertIn("```r\nplot(1)\n```\n\n" + expected, result)
        self.assertEqual(
            (asset_dir / "generated-figure-01.png").read_bytes(), image)

    def test_embedded_figure_marker_targets_affected_html(self):
        uri = self.data_uri()
        generated = (
            f'<div class="figure"><img src="{uri}" alt="chart"></div>'
        ).encode()
        ordinary = f'<p><img src="{uri}" alt="ordinary"></p>'.encode()

        self.assertIsNotNone(convert.EMBEDDED_FIGURE_RE.search(generated))
        self.assertIsNone(convert.EMBEDDED_FIGURE_RE.search(ordinary))

    def test_refreshes_changed_external_figure_asset(self):
        source_dir = self.root / "post_files" / "figure-html"
        source_dir.mkdir(parents=True)
        source = source_dir / "chart.png"
        source.write_bytes(b"new chart")
        asset_dir = self.root / "assets"
        asset_dir.mkdir()
        (asset_dir / "chart.png").write_bytes(b"old chart")

        convert.inject_figures(
            "```r\nplot(1)\n```",
            [("plot(1)", "post_files/figure-html/chart.png", "Chart")],
            self.root,
            asset_dir,
            "post",
            [],
        )

        self.assertEqual((asset_dir / "chart.png").read_bytes(), b"new chart")

    def test_copies_local_html_attachment_and_rewrites_embed_and_download(self):
        files_dir = self.root / "files"
        files_dir.mkdir()
        attachment = files_dir / "carousel.pdf"
        attachment.write_bytes(b"pdf bytes")
        asset_dir = self.root / "assets"
        body = (
            '<object data="files/carousel.pdf" type="application/pdf">\n'
            '  <a href="files/carousel.pdf" download>Download</a>\n'
            '</object>'
        )

        result = convert.convert_body(
            body, self.root, asset_dir, "post", [])

        target = "./post/carousel.pdf"
        self.assertEqual(result.count(target), 2)
        self.assertEqual((asset_dir / "carousel.pdf").read_bytes(), b"pdf bytes")

    def test_copies_local_media_source_and_rewrites_video_url(self):
        source = self.root / "simulation.mp4"
        source.write_bytes(b"video bytes")
        asset_dir = self.root / "assets"
        body = (
            '<video controls><source src="simulation.mp4" '
            'type="video/mp4"></video>'
        )

        result = convert.convert_body(
            body, self.root, asset_dir, "post", [])

        self.assertIn('src="./post/simulation.mp4"', result)
        self.assertEqual((asset_dir / "simulation.mp4").read_bytes(), b"video bytes")

    def test_video_poster_captions_and_fallback_follow_the_note(self):
        rmd = self.root / "post.Rmd"
        body = (
            '<video poster="cover photo.jpg"><source src="intro.mp4">'
            '<track src="en.vtt" kind="captions" srclang="en">'
            '<track src="https://example.org/de.vtt" kind="captions">'
            '<a href="intro.mp4">Watch</a></video>'
        )
        rmd.write_text(body, encoding="utf-8")
        (self.root / "cover photo.jpg").write_bytes(b"poster")
        (self.root / "intro.mp4").write_bytes(b"video")
        track = self.root / "en.vtt"
        cues = b"WEBVTT\n\n00:00:00.000 --> 00:00:02.000\nHello\n"
        track.write_bytes(cues + b"\n")
        dest = self.root / "assets"
        warnings = []
        result = convert.convert_body(body, self.root, dest, "post", warnings)
        self.assertEqual(warnings, [])
        self.assertIn('poster="./post/cover-photo.jpg"', result)
        self.assertIn('src="./post/en.vtt"', result)
        self.assertIn('src="https://example.org/de.vtt"', result)
        self.assertIn('href="./post/intro.mp4"', result)
        self.assertEqual((dest / "en.vtt").read_bytes(), cues)
        self.assertEqual((dest / "cover-photo.jpg").read_bytes(), b"poster")
        initial = convert.source_fingerprint(self.root, rmd)
        (self.root / "cover photo.jpg").write_bytes(b"new poster")
        updated = convert.source_fingerprint(self.root, rmd)
        self.assertNotEqual(initial, updated)
        track.write_bytes(cues.replace(b"Hello", b"Hi"))
        self.assertNotEqual(updated, convert.source_fingerprint(self.root, rmd))

    def test_unwraps_raw_html_video_fence_and_copies_media(self):
        source = self.root / "demo.mp4"
        source.write_bytes(b"video bytes")
        asset_dir = self.root / "assets"
        body = (
            '```{=html}\n<video controls><source src="demo.mp4" '
            'type="video/mp4"></video>\n```'
        )

        result = convert.convert_body(body, self.root, asset_dir, "post", [])

        self.assertIn('<video controls>', result)
        self.assertIn('src="./post/demo.mp4"', result)
        self.assertNotIn('```', result)
        self.assertEqual((asset_dir / "demo.mp4").read_bytes(), b"video bytes")

    def test_converts_video_only_vembedr_chunk_to_youtube_embed(self):
        body = (
            'Before\n\n```{r echo=FALSE}\n\n'
            'library(vembedr)\n'
            'vembedr::embed_youtube("OwKj-wgXteo")\n\n'
            '```\n\nAfter'
        )

        result = convert.convert_body(body, self.root, self.root / "assets", "post", [])

        self.assertIn('src="https://www.youtube.com/embed/OwKj-wgXteo"', result)
        self.assertNotIn("library(vembedr)", result)
        self.assertNotIn("```r", result)

    def test_keeps_vembedr_chunk_with_other_code(self):
        body = (
            '```{r}\n'
            'vembedr::embed_youtube("OwKj-wgXteo")\n'
            'print("more work")\n'
            '```'
        )

        result = convert.convert_body(body, self.root, self.root / "assets", "post", [])

        self.assertIn('```r', result)
        self.assertNotIn('<iframe', result)

    def test_extracts_and_injects_plotly_widget_in_a_local_iframe(self):
        library_dir = self.root / "post_files" / "plotly-main-2.11.1"
        library_dir.mkdir(parents=True)
        library = library_dir / "plotly-latest.min.js"
        library.write_text("window.Plotly = {};", encoding="utf-8")
        widget = {
            "x": {
                "data": [{"x": [1, 2], "y": [3, 4], "type": "scatter"}],
                "layout": {"height": 480},
                "config": {"displayModeBar": False},
            },
            "evals": [],
            "jsHooks": [],
        }
        (self.root / "post.html").write_text(
            '<pre>plot(1)</pre>'
            '<div id="widget" class="plotly html-widget"></div>'
            f'<script data-for="widget" type="application/json">'
            f'{convert.json.dumps(widget)}</script>'
            '<script src="post_files/plotly-main-2.11.1/plotly-latest.min.js"></script>',
            encoding="utf-8",
        )

        widgets = convert.extract_plotly_widgets(self.root, "post")
        result = convert.inject_plotly_widgets(
            "```r\nplot(1)\n```", widgets, self.root, self.root / "assets",
            "post", [],
        )

        self.assertIn('srcdoc="', result)
        self.assertIn('Plotly.newPlot', result)
        self.assertIn('responsive:true', result)
        self.assertIn('./post/plotly-widget-01.min.js', result)
        self.assertEqual(
            (self.root / "assets" / "plotly-widget-01.min.js").read_text(
                encoding="utf-8"),
            "window.Plotly = {};",
        )

    def test_table_preview_bounds_large_rows_and_preserves_all_wide_columns(self):
        columns = [[f"value-{col}-{row}" for row in range(10000)] for col in range(48)]
        columns[0][0] = "<script>alert(1)</script> &amp; safe"
        payload = {"x": {"data": columns, "container": "<table><thead><tr>" +
                   "".join(f"<th>Column {col}</th>" for col in range(48)) +
                   "</tr></thead></table>"}}
        result = convert.render_table_preview(payload, "https://example.com/original")
        self.assertIn("Showing 20 of 10,000 rows and all 48 columns", result)
        self.assertEqual(result.count("<tr>"), 21)
        self.assertEqual(result.count("<th>"), 48)
        self.assertIn("value-47-19", result)
        self.assertNotIn("value-47-20", result)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt; &amp; safe", result)
        self.assertIn("overflow-x:auto", result)

    def test_bad_table_and_missing_specialty_dependency_warn_without_iframe(self):
        (self.root / "post.html").write_text(
            '<pre>DT::datatable(x)</pre><div id="table" class="datatables html-widget"></div>'
            '<script data-for="table" type="application/json">'
            '{"x":{"data":[[1,2],[3]],"container":"<table><thead><tr><th>A</th><th>B</th></tr></thead></table>"}}'
            '</script><div id="graph" class="forceNetwork html-widget"></div>'
            '<script data-for="graph" type="application/json">{"x":{"links":{},"nodes":{}}}</script>'
            '<script src="post_files/htmlwidgets-1/htmlwidgets.js"></script>', encoding="utf-8")
        warnings = []
        widgets = convert.extract_output_widgets(self.root, "post", warnings)
        result = convert.inject_output_widgets("```r\nDT::datatable(x)\n```", widgets,
                                               self.root, self.root / "assets", "post",
                                               "https://example.com", warnings)
        self.assertNotIn("<iframe", result)
        self.assertNotIn("data-table-preview", result)
        self.assertTrue(any("invalid datatables" in w for w in warnings))
        self.assertTrue(any("missing or invalid forceNetwork dependency" in w for w in warnings))

    def test_packages_specialty_widget_with_local_runtime(self):
        library = self.root / "post_files" / "htmlwidgets-1" / "htmlwidgets.js"
        library.parent.mkdir(parents=True)
        library.write_text("window.HTMLWidgets={};", encoding="utf-8")
        binding = self.root / "post_files" / "forceNetwork-binding-1" / "forceNetwork.js"
        binding.parent.mkdir(parents=True)
        binding.write_text("window.bound=true;", encoding="utf-8")
        (self.root / "post.html").write_text(
            '<pre>networkD3::forceNetwork(x)</pre>'
            '<div id="graph" class="forceNetwork html-widget" style="height:384px"></div>'
            '<script data-for="graph" type="application/json">{"x":{"links":{},"nodes":{}}}</script>'
            '<script src="post_files/htmlwidgets-1/htmlwidgets.js"></script>'
            '<script src="post_files/forceNetwork-binding-1/forceNetwork.js"></script>',
            encoding="utf-8")
        warnings = []
        widgets = convert.extract_output_widgets(self.root, "post", warnings)
        result = convert.inject_output_widgets("```r\nnetworkD3::forceNetwork(x)\n```",
                                               widgets, self.root, self.root / "assets",
                                               "post", "https://example.com", warnings)
        self.assertFalse(warnings)
        self.assertIn('src="./post/widget-forcenetwork-01.htm"', result)
        frame = (self.root / "assets" / "widget-forcenetwork-01.htm").read_text()
        self.assertIn('data-for="graph"', frame)
        emitted_ref = "widget-deps/forcenetwork/post_files/forcenetwork-binding-1/forcenetwork.js"
        self.assertIn(emitted_ref, frame)
        self.assertEqual((self.root / "assets" / "widget-deps" / "forcenetwork" / "post_files" /
                          "forcenetwork-binding-1" / "forcenetwork.js").read_text(),
                         "window.bound=true;")
        current = self.root / "assets"
        for part in emitted_ref.split("/"):
            self.assertIn(part, [entry.name for entry in current.iterdir()])
            current /= part

    def test_preserves_existing_related_links_when_rebuilding(self):
        old = "before\n<!-- RELATED:BEGIN -->\n## Related notes\n- [[other|Other]]\n<!-- RELATED:END -->\n"
        new = "after\n<!-- RELATED:BEGIN -->\n<!-- RELATED:END -->\n"
        self.assertIn("- [[other|Other]]", convert.preserve_related_block(new, old))
        self.assertTrue(convert.preserve_related_block(new, old).startswith("after"))


if __name__ == "__main__":
    unittest.main()
