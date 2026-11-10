#!/usr/bin/env bash
set -e

PORT="${1:-8000}"
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=========================================================="
echo "  Nền Tảng Ôn Thi Chuẩn Đầu Ra B1 ĐHCQ — Đại Học Thủy Lợi"
echo "  Đang chạy tại: http://localhost:${PORT}"
echo "  Nhấn Ctrl+C để dừng server."
echo "=========================================================="

cd "$DIR"
python3 -m http.server "$PORT"

