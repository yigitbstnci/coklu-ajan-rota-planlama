"""Koşu ortamı kaydı. Bulunamayan bilgi tahmin edilmez: değer ``None`` olur ve ``missing`` listesine yazılır."""

from __future__ import annotations

import ctypes
import os
import platform
import re
import subprocess
from importlib import metadata as importlib_metadata
from pathlib import Path
from typing import Any

PACKAGES = ("mapf", "pytest")


def _run(cmd: list[str], cwd: Path | None = None) -> str | None:
    try:
        out = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=10, check=True)
    except (OSError, subprocess.SubprocessError):
        return None
    return out.stdout.rstrip("\n")  # baştaki boşluk porcelain biçiminin parçası


def git_info(repo_root: Path) -> dict[str, Any]:
    commit = _run(["git", "rev-parse", "HEAD"], repo_root)
    porcelain = _run(["git", "status", "--porcelain"], repo_root)
    branch = _run(["git", "rev-parse", "--abbrev-ref", "HEAD"], repo_root)
    changed = [line[3:] for line in porcelain.splitlines()] if porcelain else []
    return {
        "commit": commit.strip() if commit else None,
        "branch": branch.strip() if branch else None,
        "dirty": None if porcelain is None else bool(changed),
        "changed_files": None if porcelain is None else changed,
    }


def _cpu_model() -> str | None:
    system = platform.system()
    if system == "Darwin":
        return _run(["sysctl", "-n", "machdep.cpu.brand_string"]) or None
    if system == "Linux":
        try:
            text = Path("/proc/cpuinfo").read_text(encoding="utf-8", errors="replace")
        except OSError:
            return None
        m = re.search(r"^model name\s*:\s*(.+)$", text, re.M)
        return m.group(1).strip() if m else None
    return platform.processor() or None


def _ram_bytes() -> int | None:
    system = platform.system()
    if system == "Windows":

        class MemoryStatusEx(ctypes.Structure):
            _fields_ = [
                ("dwLength", ctypes.c_ulong),
                ("dwMemoryLoad", ctypes.c_ulong),
                ("ullTotalPhys", ctypes.c_ulonglong),
                ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong),
                ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong),
                ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
            ]

        stat = MemoryStatusEx()
        stat.dwLength = ctypes.sizeof(MemoryStatusEx)
        try:
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat)):  # type: ignore[attr-defined]
                return int(stat.ullTotalPhys)
        except (AttributeError, OSError):
            return None
        return None
    if system == "Darwin":
        out = _run(["sysctl", "-n", "hw.memsize"])
        return int(out) if out and out.isdigit() else None
    if system == "Linux":
        try:
            text = Path("/proc/meminfo").read_text(encoding="utf-8")
        except OSError:
            return None
        m = re.search(r"^MemTotal:\s*(\d+)\s*kB", text, re.M)
        return int(m.group(1)) * 1024 if m else None
    return None


def _pyproject_version(repo_root: Path) -> str | None:
    try:
        text = (repo_root / "pyproject.toml").read_text(encoding="utf-8")
    except OSError:
        return None
    m = re.search(r'^version\s*=\s*"([^"]+)"', text, re.M)
    return m.group(1) if m else None


def collect_environment(repo_root: str | Path) -> dict[str, Any]:
    root = Path(repo_root)
    packages: dict[str, str | None] = {}
    for name in PACKAGES:
        try:
            packages[name] = importlib_metadata.version(name)
        except importlib_metadata.PackageNotFoundError:
            packages[name] = None
    env: dict[str, Any] = {
        "git": git_info(root),
        "os": platform.platform() or None,
        "machine": platform.machine() or None,
        "cpu_model": _cpu_model(),
        "cpu_count": os.cpu_count(),
        "ram_bytes": _ram_bytes(),
        "python_version": platform.python_version(),
        "python_implementation": platform.python_implementation(),
        "packages": packages,
        "mapf_pyproject_version": _pyproject_version(root),
    }
    missing = [f"git.{k}" for k, v in env["git"].items() if v is None]
    missing += [k for k in ("os", "machine", "cpu_model", "cpu_count", "ram_bytes") if env[k] is None]
    missing += [f"packages.{k}" for k, v in packages.items() if v is None]
    if env["mapf_pyproject_version"] is None:
        missing.append("mapf_pyproject_version")
    env["missing"] = missing
    return env
