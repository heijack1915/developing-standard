#!/bin/bash
cd "$(dirname "$0")"

PORT=8766
PID_FILE=".server.pid"

start() {
    if [ -f "$PID_FILE" ]; then
        OLD_PID=$(cat "$PID_FILE")
        if kill -0 "$OLD_PID" 2>/dev/null; then
            echo "============================================="
            echo "  开发标准向导已经在运行中！"
            echo "  浏览器访问：http://localhost:$PORT"
            echo "  进程 PID：$OLD_PID"
            echo "============================================="
            return
        fi
        rm -f "$PID_FILE"
    fi

    echo "============================================="
    echo "  正在启动 开发标准向导 ..."
    echo "============================================="

    # 检查 Python3
    if ! command -v python3 &>/dev/null; then
        echo "❌ 未找到 Python3，请先安装 Python3"
        echo "   下载地址：https://www.python.org/downloads/"
        echo ""
        read -p "按回车键退出..."
        exit 1
    fi

    # 检查依赖
    if ! python3 -c "import streamlit" 2>/dev/null; then
        echo "📦 首次运行，正在安装依赖（约1-2分钟）..."
        pip3 install streamlit python-docx --quiet
    fi

    # 启动
    nohup python3 -m streamlit run app.py --server.port $PORT > /dev/null 2>&1 &
    echo $! > "$PID_FILE"

    # 等待启动
    for i in $(seq 1 15); do
        if curl -s "http://localhost:$PORT" > /dev/null 2>&1; then
            echo ""
            echo "============================================="
            echo "  ✅ 启动成功！"
            echo ""
            echo "  浏览器会自动打开"
            echo "  如果没有自动打开，手动访问："
            echo "  👉 http://localhost:$PORT"
            echo ""
            echo "  进程 PID：$(cat $PID_FILE)"
            echo "  关闭方式：双击「停止.command」"
            echo "============================================="

            # 自动打开浏览器
            open "http://localhost:$PORT" 2>/dev/null || xdg-open "http://localhost:$PORT" 2>/dev/null
            return
        fi
        sleep 1
    done

    echo "❌ 启动超时，请检查 Python3 是否正确安装"
    read -p "按回车键退出..."
}

stop() {
    if [ ! -f "$PID_FILE" ]; then
        echo "============================================="
        echo "  开发标准向导未在运行"
        echo "============================================="
        return
    fi

    PID=$(cat "$PID_FILE")
    if kill -0 "$PID" 2>/dev/null; then
        kill "$PID"
        rm -f "$PID_FILE"
        echo "============================================="
        echo "  已停止 开发标准向导 (PID: $PID)"
        echo "============================================="
    else
        rm -f "$PID_FILE"
        echo "============================================="
        echo "  进程已不存在，清理完成"
        echo "============================================="
    fi
}

status() {
    if [ -f "$PID_FILE" ]; then
        PID=$(cat "$PID_FILE")
        if kill -0 "$PID" 2>/dev/null; then
            echo "============================================="
            echo "  🟢 运行中  PID: $PID"
            echo "  👉 http://localhost:$PORT"
            echo "============================================="
        else
            echo "  🔴 已停止（PID文件残留，已清理）"
            rm -f "$PID_FILE"
        fi
    else
        echo "  🔴 未运行"
    fi
}

case "$1" in
    start)   start   ;;
    stop)    stop    ;;
    status)  status  ;;
    *)       start   ;;
esac
