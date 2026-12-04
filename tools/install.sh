#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Install research-agent-skills into Codex CLI (~/.codex/skills) and/or Claude Code (~/.claude/skills).

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
SKILLS_ROOT="${REPO_ROOT}/skills"

TARGET="all"
DRY_RUN=0
SELECTED_SKILLS=()

usage() {
  cat <<'EOF'
Usage: install.sh [--target codex|claude|all] [--skill NAME ...] [--dry-run] [--help]

Options:
  --target   Destination runtime: codex, claude, or all (default: all)
  --skill    Install only the named skill (repeatable; default: all skills)
  --dry-run  Print planned actions without copying files
  --help     Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      [[ $# -ge 2 ]] || { echo "Missing value for --target" >&2; exit 1; }
      TARGET="$2"
      shift 2
      ;;
    --skill)
      [[ $# -ge 2 ]] || { echo "Missing value for --skill" >&2; exit 1; }
      SELECTED_SKILLS+=("$2")
      shift 2
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

case "${TARGET}" in
  codex|claude|all) ;;
  *)
    echo "Invalid --target '${TARGET}' (expected codex, claude, or all)" >&2
    exit 1
    ;;
esac

if [[ ! -d "${SKILLS_ROOT}" ]]; then
  echo "Skills directory not found: ${SKILLS_ROOT}" >&2
  exit 1
fi

AVAILABLE_SKILLS=()
while IFS= read -r dir; do
  AVAILABLE_SKILLS+=("$(basename "${dir}")")
done < <(find "${SKILLS_ROOT}" -mindepth 1 -maxdepth 1 -type d | sort)

if [[ ${#SELECTED_SKILLS[@]} -eq 0 ]]; then
  SELECTED_SKILLS=("${AVAILABLE_SKILLS[@]}")
else
  for s in "${SELECTED_SKILLS[@]}"; do
    found=0
    for a in "${AVAILABLE_SKILLS[@]}"; do
      if [[ "${s}" == "${a}" ]]; then
        found=1
        break
      fi
    done
    if [[ ${found} -eq 0 ]]; then
      echo "Unknown skill '${s}'. Available: ${AVAILABLE_SKILLS[*]}" >&2
      exit 1
    fi
  done
fi

TARGET_DIRS=()
if [[ "${TARGET}" == "codex" || "${TARGET}" == "all" ]]; then
  TARGET_DIRS+=("$HOME/.codex/skills")
fi
if [[ "${TARGET}" == "claude" || "${TARGET}" == "all" ]]; then
  TARGET_DIRS+=("$HOME/.claude/skills")
fi

for base_dir in "${TARGET_DIRS[@]}"; do
  if [[ ${DRY_RUN} -eq 0 ]]; then
    mkdir -p "${base_dir}"
  fi
  for skill_name in "${SELECTED_SKILLS[@]}"; do
    src_dir="${SKILLS_ROOT}/${skill_name}"
    dst_dir="${base_dir}/${skill_name}"
    if [[ ${DRY_RUN} -eq 1 ]]; then
      echo "[DRY-RUN] ${src_dir} -> ${dst_dir}"
      continue
    fi
    rm -rf "${dst_dir}"
    cp -R "${src_dir}" "${dst_dir}"
    find "${dst_dir}" -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
    find "${dst_dir}" -type f -name "*.pyc" -delete 2>/dev/null || true
    echo "[INSTALLED] ${skill_name} -> ${dst_dir}"
  done
done
