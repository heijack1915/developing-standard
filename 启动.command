#!/bin/bash
cd "$(dirname "$0")"
bash dev-standard.sh start
echo ""
read -p "按回车键关闭此窗口..."
