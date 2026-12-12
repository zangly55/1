"""Round-trip synthetic records through the same Word exporter used by the skill."""
import sys
import unittest
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory

from docx import Document
from docx.document import Document as WordDocument

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from md_to_gongwen_docx import cn_num, convert_markdown_to_docx


class TestRecordFields(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.src = Path(folder.name) / "合成.md"
        self.out = self.src.with_suffix(".docx")

    def export(self, source):
        self.src.write_bytes(source.encode("utf-8"))
        convert_markdown_to_docx(self.src, self.out)
        return Document(self.out)

    def test_headings_preserve_facts_and_renumber_explicit_prefixes(self):
        doc = self.export(
            "# 2026年检查记录\n## 001号检材\n## 2026年12月12日检查记录\n"
            "## 2026.12.12 记录\n## 001 号\n## 3. 清单\n### （二）来源\n"
            "#### 4、检查\n##### (3) 结果\n正文"
        )
        self.assertEqual([p.text for p in doc.paragraphs], [
            "2026年检查记录", "一、001号检材", "二、2026年12月12日检查记录",
            "三、2026.12.12 记录", "四、001 号", "五、清单", "（一）来源",
            "1. 检查", "（1）结果", "正文",
        ])

    def test_literals_in_body_list_quote_code_and_table(self):
        literal = r"C:\demo\_A_\file.txt 与 SN****0041"
        marked = r"`C:\demo\_A_\file.txt` 与 `SN****0041`"
        for value in (marked, literal):
            with self.subTest(value=value):
                doc = self.export(
                    f"{value}\n\n- {value}\n> {value}\n```\n{literal}\n```\n"
                    f"| 字段 |\n| --- |\n| {value} |\n"
                )
                self.assertEqual([p.text for p in doc.paragraphs[:4]],
                                 [literal, "1. " + literal, literal, literal])
                self.assertEqual(doc.tables[0].cell(1, 0).text, literal)

    def test_table_boundaries(self):
        doc = self.export(
            "|名称|范围|状态|\n|:---|---:|---|\n"
            "|附件A|照片\\|视频|部分完成|\n||数据|已完成|\n|附件B|数据||\n"
            "|附件C|`甲|乙`|待核|\n|附件D|``a`|b``|待核\n"
        )
        rows = [[cell.text for cell in row.cells] for row in doc.tables[0].rows]
        self.assertEqual(rows, [
            ["名称", "范围", "状态"], ["附件A", "照片|视频", "部分完成"],
            ["", "数据", "已完成"], ["附件B", "数据", ""],
            ["附件C", "甲|乙", "待核"], ["附件D", "a`|b", "待核"],
        ])

    def test_bad_table_rejected_before_overwriting_previous_output(self):
        self.out.write_bytes(b"previous")
        for malformed in ("|多|了|一列|", "|少一列|", "|---|"):
            with self.subTest(row=malformed):
                with self.assertRaisesRegex(ValueError, "第 5 行.*2 列"):
                    self.export("---\nkind: example\n---\n|甲|乙|\n" + malformed)
                self.assertEqual(self.out.read_bytes(), b"previous")

    def test_markdown_and_confirmation_marker(self):
        doc = self.export("- **重点**、*普通*、__样例__、_描述_、〔待确认：字段〕")
        self.assertEqual(doc.paragraphs[0].text, "1. 重点、普通、样例、描述、〔待确认：字段〕")

    def test_bom_horizontal_rules_and_only_first_title_override(self):
        self.src.write_text("\ufeff# 第一份\n\n# 第二份\n\n正文", encoding="utf-8")
        convert_markdown_to_docx(self.src, self.out, "合成示例")
        self.assertEqual([p.text for p in Document(self.out).paragraphs], ["合成示例", "第二份", "正文"])
        doc = self.export("---\n起始字段\n---\n补充")
        self.assertEqual([p.text for p in doc.paragraphs], ["起始字段", "补充"])
        doc = self.export("---\nkind: sample\ntags:\n  - demo\n---\n正文")
        self.assertEqual([p.text for p in doc.paragraphs], ["正文"])

    def test_literal_backslashes_and_short_marks_in_tables(self):
        doc = self.export("| 值 | 原始 |\n| --- | --- |\n| a\\|b | `a\\|b` |\n"
                          "| ```x`|y``` | `  padded  ` |\n")
        rows = [[cell.text for cell in row.cells] for row in doc.tables[0].rows]
        self.assertEqual(rows, [["值", "原始"], ["a|b", "a\\|b"], ["x`|y", "  padded  "]])
        doc = self.export("| A | B |\n| - | : |\n")
        self.assertEqual([c.text for c in doc.tables[0].rows[1].cells], ["-", ":"])

    def test_preserve_fenced_lines_and_shorter_markers(self):
        lines = ["  001  ", "", "  b\t", "```", "````text", "~~~", "中文"]
        doc = self.export("````text\r\n" + "\r\n".join(lines) + "\r\n`````\n~~~\nEND\n~~~")
        self.assertEqual([p.text for p in doc.paragraphs], lines + ["END"])

    def test_preserve_explicit_list_numbers(self):
        doc = self.export("001. 编号\n14) 记录\n（003） 字段\n\n- 条目\n- 条目")
        self.assertEqual([p.text for p in doc.paragraphs],
                         ["001. 编号", "14) 记录", "（003） 字段", "1. 条目", "2. 条目"])
        self.assertEqual([cn_num(n) for n in (10, 101, 110, 111, 1000, 1010, 1100)],
                         ["十", "一百零一", "一百一十", "一百一十一", "一千", "一千零一十", "一千一百"])

    def test_empty_invalid_and_unfinished_input_preserves_previous(self):
        self.out.write_bytes(b"previous")
        for value in ("", "   \n---\n", "# 空稿\n## 仅标题", "| 表头 |\n| --- |\n|  |",
                      "# 题目\n\n```\n正文", "~~~text\n正文\n```", "A\x00B", "A\x0cB"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    self.export(value)
                self.assertEqual(self.out.read_bytes(), b"previous")
        self.assertEqual(list(self.out.parent.glob(".record-*")), [])

    def test_output_cannot_replace_source(self):
        self.src.write_text("正文", encoding="utf-8")
        for destination in (self.src, self.src.with_suffix(".txt")):
            with self.assertRaises(ValueError):
                convert_markdown_to_docx(self.src, destination)
        self.assertEqual(self.src.read_text(encoding="utf-8"), "正文")
        self.assertFalse(self.src.with_suffix(".txt").exists())

    def test_write_interrupted_and_destination_busy(self):
        def partial(_doc, path):
            Path(path).write_bytes(b"partial")
            raise OSError("simulated write failure")
        self.out.write_bytes(b"previous")
        for failure in (patch.object(WordDocument, "save", partial),
                        patch.object(Path, "replace", side_effect=PermissionError("busy"))):
            with failure, self.assertRaises(OSError):
                self.export("正文")
            self.assertEqual(self.out.read_bytes(), b"previous")
            self.assertEqual(list(self.out.parent.glob(".record-*")), [])

    def test_readback_must_match_text_and_cell_order(self):
        original = WordDocument.save

        def altered(doc, path):
            doc.tables[0].cell(1, 0).text = "different"
            original(doc, path)

        self.out.write_bytes(b"previous")
        with patch.object(WordDocument, "save", altered), self.assertRaisesRegex(ValueError, "回读"):
            self.export("正文\n\n| A |\n| --- |\n| 12 |")
        self.assertEqual(self.out.read_bytes(), b"previous")
        self.assertEqual(list(self.out.parent.glob(".record-*")), [])

    def test_concurrent_source_or_output_change(self):
        original = WordDocument.save
        for target in (self.src, self.out):
            def concurrent(doc, path):
                original(doc, path)
                target.write_bytes(b"new independent revision")
            self.out.write_bytes(b"previous")
            with patch.object(WordDocument, "save", concurrent), self.assertRaisesRegex(ValueError, "已变化"):
                self.export("正文")
            self.assertEqual(target.read_bytes(), b"new independent revision")
            if target == self.src:
                self.assertEqual(self.out.read_bytes(), b"previous")
            self.assertEqual(list(self.out.parent.glob(".record-*")), [])

    def test_heading_and_repeated_header_stay_with_content(self):
        doc = self.export("# 示例标题\n## 范围\n正文\n### 明细\n| 表头 | 列 |\n| --- | --- |\n| 值 | 项 |")
        for i in (0, 1, 3):
            self.assertTrue(doc.paragraphs[i].paragraph_format.keep_with_next)
            self.assertTrue(doc.paragraphs[i].paragraph_format.keep_together)
        self.assertFalse(doc.paragraphs[2].paragraph_format.keep_with_next)
        table = doc.tables[0]
        self.assertTrue(all(c.paragraphs[0].paragraph_format.keep_with_next for c in table.rows[0].cells))
        self.assertFalse(any(c.paragraphs[0].paragraph_format.keep_with_next for c in table.rows[1].cells))
        self.assertTrue(table.rows[0]._tr.xpath("./w:trPr/w:tblHeader"))


if __name__ == "__main__":
    unittest.main()
