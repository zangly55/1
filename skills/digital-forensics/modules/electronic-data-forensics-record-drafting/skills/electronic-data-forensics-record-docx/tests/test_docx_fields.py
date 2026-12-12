"""Round-trip synthetic records through the same Word exporter used by the skill."""
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from docx import Document

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from md_to_gongwen_docx import convert_markdown_to_docx


class TestRecordFields(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.src = Path(folder.name) / "合成.md"
        self.out = self.src.with_suffix(".docx")

    def export(self, source):
        self.src.write_text(source, encoding="utf-8")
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


if __name__ == "__main__":
    unittest.main()
