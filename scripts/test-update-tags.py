#!/usr/bin/env python3
"""更新タグ検査の優先順・対象外行・フックの終了コードを固定する。pytest は要らない。"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import sys
import tempfile
import traceback
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "scripts" / "check-update-tags.py"

_spec = importlib.util.spec_from_file_location("check_update_tags", MODULE_PATH)
if _spec is None or _spec.loader is None:
    print("scripts/check-update-tags.py を読み込めない", file=sys.stderr)
    sys.exit(1)
check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check)

GOOD_DIGEST = """\
## 今日のハイライト
### 1. [新機能] 検索を足した — 横断して引ける
### 2. [料金+破壊的変更] 従量を既定オン — 請求が増える
### 3. [破壊的変更+新機能] 置換と追加 — 移行が要る
### 4. [料金+新機能] 有料枠を追加 — 選べる幅が増える
## カテゴリ別まとめ
- [観測] 親項目の本文
  - タグなしの入れ子は見ない
  - [未知+未知+未知] 入れ子の複合も見ない
- （ハイライト1参照）
- （ハイライト参照）
- （ハイライト１参照）
- https://example.com/only-url
- http://example.com/also-only
- 直近の期限は来週
## 注目スケジュール
- タグの無い予定をここに置く
## 採録を見送った案件
- タグの無い見送り
## 改善メモ
- タグの無いメモ
"""

BAD_DIGEST = """\
## 今日のハイライト
### 1. [新機能+破壊的変更] 順序が逆 — 含意
### 2. [新機能] ハイフン区切り - 含意
## 本文
- タグが無い行
- [未知] 知らないタグ
- [廃止+新機能+料金] 三つ並べた
- https://example.com/path 補足がある
"""

DAILY_TEXT = """\
## その他
- タグなしでもここでは見ない
- [未知] 未知でも見ない
## カテゴリ別まとめ
- [新機能] **見出し** — 本文は足りている
- [新機能] 太字とダッシュが無い
"""

BAD_DAILY_BODY = "## カテゴリ別まとめ\n- タグなし\n"

TAGS = [
    "廃止",
    "破壊的変更",
    "セキュリティ",
    "料金",
    "新機能",
    "仕様",
    "予定",
    "動向",
    "版更新",
    "据え置き",
    "観測",
]


def run_case(name: str, fn, errors: list[str]) -> None:
    try:
        fn()
    except Exception:
        errors.append(f"{name}:\n{traceback.format_exc()}")


def case_tag_order() -> None:
    assert check.ORDER == TAGS
    assert len(TAGS) == 11
    for tag in TAGS:
        assert check.tag_error(tag) is None, tag
    for token in ("料金+破壊的変更", "破壊的変更+新機能", "料金+新機能"):
        assert check.tag_error(token) is None, token
    for token in ("新機能+破壊的変更", "新機能+新機能"):
        assert check.tag_error(token) == "副は主より優先順が下", token
    assert check.tag_error("廃止+新機能+料金") == "主は1語、副は1語まで"
    assert check.tag_error("未知") == "11語以外"
    assert check.tag_error("新機能+") == "11語以外"


def case_good_digest() -> None:
    assert "\u2014" in GOOD_DIGEST
    assert "ハイライト\uff11参照" in GOOD_DIGEST
    assert " - " in BAD_DIGEST.splitlines()[2]
    assert "\u2014" not in BAD_DIGEST.splitlines()[2]
    assert check.check_text(GOOD_DIGEST, "digest") == []


def case_bad_digest() -> None:
    expected = [
        "2: [新機能+破壊的変更] 副は主より優先順が下",
        "3: ハイライトは「### N. [タグ] タイトル — 含意」",
        "5: 項目の行頭に [タグ] が無い",
        "6: [未知] 11語以外",
        "7: [廃止+新機能+料金] 主は1語、副は1語まで",
        "8: 項目の行頭に [タグ] が無い",
    ]
    assert check.check_text(BAD_DIGEST, "digest") == expected


def case_daily_section() -> None:
    expected = [
        "6: カテゴリ行は「- [タグ] **見出し** — 本文」",
    ]
    assert check.check_text(DAILY_TEXT, "daily") == expected


def case_rollout_and_kind() -> None:
    assert check.kind_of(Path("daily/2026/ai-news-daily-2026-09-24.md")) == "daily"
    assert check.kind_of(Path("ai-news-2026-09-24.md")) == "digest"
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        old = root / "ai-news-daily-2026-09-23.md"
        new = root / "ai-news-daily-2026-09-24.md"
        old.write_text(BAD_DAILY_BODY, encoding="utf-8")
        new.write_text(BAD_DAILY_BODY, encoding="utf-8")
        assert check.check_file(old) == []
        got = check.check_file(new)
        assert got == ["2: カテゴリ行は「- [タグ] **見出し** — 本文」"]
        assert check.kind_of(new) == "daily"


def case_missing_file() -> None:
    missing = Path("/tmp/ai-news-update-tags-missing/ai-news-daily-2026-09-24.md")
    assert not missing.exists()
    assert check.check_file(missing) == [f"ファイルが無い: {missing}"]


def case_hook_targets() -> None:
    def staged(args):
        assert args == ["diff", "--cached", "--name-only"]
        return ["README.md", "daily/2026/ai-news-daily-2026-10-01.md", "notes.txt"]

    with patch.object(check, "git_lines", side_effect=staged):
        paths = check.hook_targets("git commit -m '日次'")
    assert paths == [Path("daily/2026/ai-news-daily-2026-10-01.md")]

    calls = []

    def pushed(args):
        calls.append(list(args))
        if args == ["diff", "--name-only", "origin/main...HEAD"]:
            return []
        if args == ["diff", "--name-only", "HEAD~1", "HEAD"]:
            return ["README.md", "daily/2026/ai-news-2026-10-01.md"]
        raise AssertionError(args)

    with patch.object(check, "git_lines", side_effect=pushed):
        paths = check.hook_targets("git push origin main")
    assert calls == [
        ["diff", "--name-only", "origin/main...HEAD"],
        ["diff", "--name-only", "HEAD~1", "HEAD"],
    ]
    assert paths == [Path("daily/2026/ai-news-2026-10-01.md")]

    def porcelain(args):
        assert args == ["status", "--porcelain"]
        return [
            "R  daily/2026/ai-news-old.md -> daily/2026/ai-news-daily-2026-09-24.md",
            " M README.md",
        ]

    with patch.object(check, "git_lines", side_effect=porcelain):
        paths = check.hook_targets("git commit --all -m '改名'")
    assert paths == [Path("daily/2026/ai-news-daily-2026-09-24.md")]


def case_ci_targets() -> None:
    seen = []

    def fake(args):
        seen.append(list(args))
        return ["README.md", "daily/2026/ai-news-daily-2026-09-24.md"]

    zeros = "0" * 40
    with patch.object(check, "git_lines", side_effect=fake):
        paths = check.ci_targets(zeros)
    assert seen[-1] == ["diff", "--name-only", "HEAD~1", "HEAD"]
    assert paths == [Path("daily/2026/ai-news-daily-2026-09-24.md")]

    with patch.object(check, "git_lines", side_effect=fake):
        paths = check.ci_targets("abc123")
    assert seen[-1] == ["diff", "--name-only", "abc123", "HEAD"]
    assert paths == [Path("daily/2026/ai-news-daily-2026-09-24.md")]


def invoke_hook(raw: str, git_lines=None) -> tuple[int, str, str]:
    stdout = io.StringIO()
    stderr = io.StringIO()
    with contextlib.ExitStack() as stack:
        stack.enter_context(patch.object(check.sys, "stdin", io.StringIO(raw)))
        if git_lines is not None:
            stack.enter_context(patch.object(check, "git_lines", side_effect=git_lines))
        stack.enter_context(contextlib.redirect_stdout(stdout))
        stack.enter_context(contextlib.redirect_stderr(stderr))
        code = check.run_hook()
    return code, stdout.getvalue(), stderr.getvalue()


def payload(key: str, command: str) -> str:
    return json.dumps({"tool_input": {key: command}}, ensure_ascii=False)


def case_run_hook() -> None:
    for raw in ("", "   \n", "{", "not-json"):
        code, stdout, _stderr = invoke_hook(raw)
        assert code == 0, raw
        assert stdout == "", raw

    for key, command in (
        ("command", "git status"),
        ("cmd", "ls -la"),
        ("command", "python3 scripts/test-update-tags.py"),
    ):
        code, stdout, _stderr = invoke_hook(payload(key, command))
        assert code == 0, (key, command, code)
        assert stdout == "", (key, command, stdout)

    with tempfile.TemporaryDirectory() as directory:
        good = Path(directory) / "ai-news-2026-10-19.md"
        bad = Path(directory) / "ai-news-2026-10-20.md"
        good.write_text(GOOD_DIGEST, encoding="utf-8")
        bad.write_text(BAD_DIGEST, encoding="utf-8")

        def staged_good(args):
            assert args == ["diff", "--cached", "--name-only"]
            return [str(good), "README.md"]

        def staged_bad(args):
            assert args == ["diff", "--cached", "--name-only"]
            return [str(bad), "README.md"]

        for key in ("command", "cmd"):
            code, stdout, stderr = invoke_hook(
                payload(key, "git commit -m '合格ダイジェスト'"),
                staged_good,
            )
            assert code == 0, (key, code, stdout, stderr)
            assert stdout == "", (key, stdout)
            assert "合格" in stderr, (key, stderr)

            code, stdout, stderr = invoke_hook(
                payload(key, "git commit -m '不合格ダイジェスト'"),
                staged_bad,
            )
            assert code == 2, (key, code, stdout, stderr)
            assert stdout == "", (key, stdout)
            assert "不一致のままコミット・push しない" in stderr, (key, stderr)


def case_main_codes() -> None:
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        assert check.main([]) == 1
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        old = root / "ai-news-daily-2026-09-23.md"
        new = root / "ai-news-daily-2026-09-24.md"
        old.write_text(BAD_DAILY_BODY, encoding="utf-8")
        new.write_text(BAD_DAILY_BODY, encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            assert check.main([str(old)]) == 0
            assert check.main([str(new)]) == 1


def problems() -> list[str]:
    errors: list[str] = []
    cases = [
        ("11語と複合タグの優先順", case_tag_order),
        ("参照行・URLのみ・直近の期限・対象外見出し・入れ子はエラーにしない", case_good_digest),
        ("壊れたダイジェストは行番号つきで不合格", case_bad_digest),
        ("日次はその他を見ず太字とダッシュの無いカテゴリ行だけを指摘する", case_daily_section),
        ("適用開始日と日次の種別", case_rollout_and_kind),
        ("日付付きで実体が無いファイル", case_missing_file),
        ("フックの対象ファイル", case_hook_targets),
        ("CIの比較元", case_ci_targets),
        ("フックの標準出力と終了コード", case_run_hook),
        ("コマンドラインの終了コード", case_main_codes),
    ]
    for name, fn in cases:
        run_case(name, fn, errors)
    return errors


def main() -> int:
    found = problems()
    if found:
        print("更新タグ検査の単体テストが不合格", file=sys.stderr)
        for error in found:
            print(f"  {error}", file=sys.stderr)
        return 1
    print("合格")
    return 0


if __name__ == "__main__":
    sys.exit(main())
