"""figure.json 의 evidence 가 실제로 있는 파일과 줄을 가리키는지 확인한다."""

import re
from pathlib import Path, PurePosixPath

from domyeon.figure.kinds import brief
from domyeon.findings import Finding

NAME = "근거"
MAX_BYTES = 5_000_000

_ROOT_MARKS = ("domyeon.toml", ".git")
_LINES = re.compile(r"^(.+?):(\d+)(?:-(\d+))?$")
_FILE_LIKE = re.compile(r"^\S+$")
# 이름만 보고 열지 않는 파일
_PRIVATE = re.compile(
    r"^(?:\.env(?:\..+)?|.+\.(?:pem|key|p12|pfx|jks|keystore)|id_(?:rsa|dsa|ecdsa|ed25519)"
    r"|credentials(?:\..+)?|secrets?\.(?:json|ya?ml|toml|properties|txt))$",
    re.IGNORECASE,
)


def project_root(folder: Path) -> Path | None:
    folder = folder.resolve()
    for mark in _ROOT_MARKS:
        for parent in (folder, *folder.parents):
            if (parent / mark).exists():
                return parent
    return None


def _is_path(item: str) -> bool:
    """공백이 없고 폴더 구분이나 확장자가 있으면 경로로 본다. 주소와 설명 글은 제외."""
    if "://" in item or not _FILE_LIKE.match(item):
        return False
    path = _LINES.match(item)
    name = path.group(1) if path else item
    return "/" in name or "\\" in name or bool(PurePosixPath(name).suffix) or name.startswith(".")


def _problem(root: Path, item: str) -> str | None:
    match = _LINES.match(item)
    name = match.group(1) if match else item
    path = Path(name)
    if path.is_absolute() or ".." in path.parts or "\\" in name:
        return "프로젝트 루트 기준의 상대 경로가 아님"
    target = root / path
    if not target.exists():
        return "파일 없음"
    if not target.resolve().is_relative_to(root):
        return "프로젝트 밖을 가리킴"
    if _PRIVATE.match(path.name) or _PRIVATE.match(target.resolve().name):
        return "비밀값이 들어 있을 수 있는 파일: 근거로 쓰지 않음 (열어 보지 않음)"
    if match is None:
        return None
    if target.is_dir():
        return "폴더에 줄 번호를 지정함"
    first = int(match.group(2))
    last = int(match.group(3) or first)
    if first < 1 or last < first:
        return "줄 범위가 잘못됨"
    if target.stat().st_size > MAX_BYTES:
        return "파일이 커서 줄을 확인하지 않음"
    try:
        lines = target.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return "글자 파일이 아니라 줄을 확인하지 못함"
    if last > len(lines):
        return f"파일은 {len(lines)}줄까지 있음"
    if not any(line.strip() for line in lines[first - 1 : last]):
        return "가리킨 줄이 비어 있음"
    return None


def check_evidence(folder: Path, evidence: list[str]) -> list[Finding]:
    """있는지만 확인한다. 그 내용이 그림을 뒷받침하는지는 판정하지 않는다."""
    if not evidence:
        return []
    paths = [item for item in dict.fromkeys(evidence) if _is_path(item)]
    others = len(set(evidence)) - len(paths)
    if not paths:
        return []
    root = project_root(folder)
    if root is None:
        return [
            Finding("warn", NAME, "경로를 확인하지 못함: 프로젝트 루트(domyeon.toml, .git) 없음")
        ]
    found = [(item, _problem(root, item)) for item in paths]
    bad = [f"{item} ({problem})" for item, problem in found if problem]
    if bad:
        return [Finding("warn", NAME, f"확인할 근거: {brief(bad)}")]
    extra = f", 경로가 아니라 확인하지 않은 근거 {others}개" if others else ""
    return [Finding("ok", NAME, f"근거 경로 {len(paths)}개 있음{extra}")]
