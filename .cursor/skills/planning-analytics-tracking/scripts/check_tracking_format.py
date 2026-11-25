"""检查联盟式六列事件字段块；两个输入均为飞书导出的 xlsx，只读。"""
import argparse
from collections import Counter
from pathlib import Path
from zipfile import BadZipFile

from openpyxl import load_workbook
from openpyxl.utils import get_column_letter


FIELDS = ("通用表头", "字段类型", "字段说明", "", "必要性", "字段备注")
OVERVIEW = ("功能名", "需求描述", "", "", "目的", "")
REQUIRED = ("title", "overview", "overview_header", "event", "name",
            "description", "fields", "field", "summary", "summary_text")


def label(sheet, row, col=1):
    return str(sheet.cell(row, col).value or "").strip()


def role_rows(sheet):
    section = ""
    for row in range(1, sheet.max_row + 1):
        a = label(sheet, row)
        title = a.lstrip("#").strip()
        if not a:
            continue
        if row == 1:
            kind = "title"
        elif title == "需求描述总览":
            section = kind = "overview"
        elif title in ("打点说明总结", "待确认事项"):
            section = kind = "summary" if title == "打点说明总结" else "pending"
        elif a.startswith("#") or label(sheet, row+1) == "表名":
            if label(sheet, row+1) == "表名" and not title.startswith("公共维度"):
                section = kind = "event"
            else:
                section = kind = "section"
        elif a in ("表名", "功能描述", "通用表头", "功能名"):
            kind = {"表名":"name", "功能描述":"description", "通用表头":"fields",
                    "功能名":"overview_header"}[a]
        elif section in ("summary", "pending"):
            kind = section + "_text"
        elif section == "overview":
            kind = "overview_row"
        elif section == "event" or label(sheet, row, 2) == "string":
            kind = "field"
        else:
            kind = "body"
        yield row, kind


def color(value):
    return (value.type, value.value, value.tint) if value else None


def appearance(cell):
    return {
        "底色": (cell.fill.patternType, color(cell.fill.fgColor)),
        "字色": color(cell.font.color),
        "字体/字号/粗体": (cell.font.name, cell.font.sz, cell.font.b),
        "对齐": (cell.alignment.horizontal, cell.alignment.vertical),
        "边框": tuple((edge.style, color(edge.color)) if edge else None
                    for edge in (cell.border.left, cell.border.right,
                                 cell.border.top, cell.border.bottom)),
    }


def merges_by_row(sheet):
    result = {}
    for area in sheet.merged_cells.ranges:
        for r in range(area.min_row, area.max_row+1):
            result.setdefault(r, set()).add((area.min_col, area.max_col,
                                             area.min_row-r, area.max_row-r))
    return result


def check(reference, target):
    errors = []
    examples = {}
    for row, kind in role_rows(reference):
        examples.setdefault(kind, row)
    missing = set(REQUIRED) - examples.keys()
    if missing:
        raise ValueError("基准页签未识别为六列事件样表，缺少 " + ", ".join(sorted(missing)))
    for kind, expected in (("fields", FIELDS), ("overview_header", OVERVIEW)):
        if tuple(label(reference, examples[kind], col) for col in range(1,7)) != expected:
            raise ValueError("基准页签采用其他列结构，请按所选模板另行核验")
    for col in "ABCDEF":
        if abs(target.column_dimensions[col].width-reference.column_dimensions[col].width) > 0.05:
            errors.append(f"{col} 列宽与基准不同")
    ref_merges, actual_merges = merges_by_row(reference), merges_by_row(target)
    counts = Counter()
    for r, kind in role_rows(target):
        counts[kind] += 1
        base = examples.get(kind)
        if base is None:
            errors.append(f"A{r}：样表缺少 {kind} 类型的对照行")
            continue
        if actual_merges.get(r) != ref_merges.get(base):
            errors.append(f"第 {r} 行合并范围与样表第 {base} 行不同")
        content = tuple(label(target, r, col) for col in range(1,7))
        if kind == "fields" and content != FIELDS:
            errors.append(f"第 {r} 行字段表头或 D 列留空位置错误")
        if kind == "overview_header" and content != OVERVIEW:
            errors.append(f"第 {r} 行总览列位错误")
        if kind in ("event", "name"):
            start = r+1 if kind == "event" else r
            sequence = [label(target, start+offset) for offset in range(3)]
            if sequence != ["表名", "功能描述", "通用表头"] or label(target,start+3,2) != "string":
                errors.append(f"A{r}：事件块须包含表名、功能描述、字段表头及字段行")
        if kind in ("description","name") and not content[1]:
            errors.append(f"B{r}：缺少{content[0]}内容")
        if kind == "field" and (content[1] != "string" or content[3] or not content[2] or not content[4]):
            errors.append(f"第 {r} 行：检查 B 列类型、C 列说明、D 列留空和 E 列必要性")
        if actual_merges.get(r) == {(1,6,0,0)}:
            cols = (1,)
        else:
            cols = range(1,7)
        for col in cols:
            actual = appearance(target.cell(r,col))
            expected = appearance(reference.cell(base,col))
            changed = [key for key in expected if actual[key] != expected[key]]
            if changed:
                errors.append(f"{get_column_letter(col)}{r} 对照样表第 {base} 行：" + "、".join(changed))
    errors.extend("未找到必要结构：" + kind for kind in REQUIRED if not counts[kind])
    if counts["pending"] and not counts["pending_text"]:
        errors.append("待确认事项缺少正文")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path, help="原始联盟样表导出件")
    parser.add_argument("target", type=Path, help="本次写回飞书后重新导出的文件")
    parser.add_argument("--reference-sheet", default="数据打点")
    parser.add_argument("--target-sheet", default="数据打点")
    args = parser.parse_args()
    try:
        if args.reference.samefile(args.target) and args.reference_sheet == args.target_sheet:
            raise ValueError("基准页与目标页相同")
        ref = load_workbook(args.reference)[args.reference_sheet]
        target = load_workbook(args.target)[args.target_sheet]
        errors = check(ref, target)
    except (KeyError, ValueError, OSError, BadZipFile) as exc:
        parser.exit(2, f"无法核验：{exc}\n")
    if errors:
        print(f"格式未通过，共 {len(errors)} 处。")
        print("\n".join(errors[:20]))
        return 1
    print("六列事件样表的列位、事件块、样式及合并检查通过；请另核内容与实际文字显示。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
