#!/usr/bin/env python3
"""CFD 平均值计算主程序（主入口）"""

import sys
import os
import re
import csv

# 默认步数配置
DEFAULT_STEPS = {
    "rans": 1000,
    "des": 5000,
    "ddes": 5000,
}

# 支持的文件扩展名
SUPPORTED_EXTENSIONS = ['.csv', '.txt', '.xls', '.xlsx']


def detect_method(user_input: str) -> str:
    """
    从用户输入中检测 CFD 计算方法

    返回:
        'rans', 'des', 'ddes', 或 'unknown'
    """
    input_lower = user_input.lower()

    if re.search(r'\brans\b', input_lower):
        return "rans"
    elif re.search(r'\bddes\b', input_lower):
        return "ddes"
    elif re.search(r'\bdes\b', input_lower):
        return "des"

    return "unknown"


def get_default_steps(method: str) -> int:
    """根据方法获取默认步数"""
    return DEFAULT_STEPS.get(method, 1000)


def read_excel_file(file_path: str):
    """读取 Excel 文件并返回数据"""
    try:
        import openpyxl
    except ImportError:
        return None, "缺少 openpyxl 库，请使用 pip install openpyxl 安装"

    try:
        wb = openpyxl.load_workbook(file_path, data_only=True)
        ws = wb.active
        data = []
        for row in ws.iter_rows(values_only=True):
            if row and len(row) >= 2:
                try:
                    step = float(row[0])
                    value = float(row[1])
                    data.append((step, value))
                except (ValueError, TypeError):
                    continue
        return data, None
    except Exception as e:
        return None, f"读取 Excel 文件失败：{str(e)}"


def read_csv_file(file_path: str):
    """读取 CSV 文件并返回数据"""
    try:
        data = []
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            header = next(reader, None)  # 跳过表头
            for row in reader:
                if len(row) >= 2:
                    try:
                        step = float(row[0])
                        value = float(row[1])
                        data.append((step, value))
                    except ValueError:
                        continue
        return data, None
    except Exception as e:
        return None, f"读取 CSV 文件失败：{str(e)}"


def read_text_file(file_path: str):
    """读取文本文件并返回数据"""
    try:
        data = []
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        # 跳过第一行表头
        for line in lines[1:]:
            line = line.strip()
            if not line:
                continue
            # 自动检测分隔符：逗号、空格或制表符
            if ',' in line:
                parts = line.split(',')
            else:
                parts = line.split()

            if len(parts) >= 2:
                try:
                    step = float(parts[0])
                    value = float(parts[1])
                    data.append((step, value))
                except ValueError:
                    continue
        return data, None
    except Exception as e:
        return None, f"读取文本文件失败：{str(e)}"


def read_cfd_data(file_path: str, num_steps: int):
    """
    读取 CFD 数据文件并返回后 N 步的数据

    参数:
        file_path: 数据文件路径
        num_steps: 需要平均的步数（从后往前）

    返回:
        (step_values, data_values) 元组，分别为步数列表和数据值列表
    """
    if not os.path.exists(file_path):
        return None, f"文件不存在：{file_path}"

    # 检测文件扩展名并选择读取方式
    ext = os.path.splitext(file_path)[1].lower()

    if ext == '.csv':
        data, error = read_csv_file(file_path)
    elif ext in ['.xls', '.xlsx']:
        data, error = read_excel_file(file_path)
    elif ext == '.txt':
        data, error = read_text_file(file_path)
    else:
        # 尝试文本文件
        data, error = read_text_file(file_path)

    if error:
        return None, error

    if len(data) == 0:
        return None, "文件中没有找到有效的数据"

    if len(data) < num_steps:
        return None, f"数据步数 ({len(data)}) 少于请求的平均步数 ({num_steps})"

    # 取后 N 步
    recent_data = data[-num_steps:]
    step_values = [row[0] for row in recent_data]
    data_values = [row[1] for row in recent_data]

    return step_values, data_values


def calculate_average(file_path, num_steps):
    """
    计算后 N 步的平均值

    返回:
        (steps, average, min_val, max_val, std_dev) 元组
    """
    steps, values = read_cfd_data(file_path, num_steps)

    if steps is None:
        return None, None, None, None, None, values  # values 包含错误信息

    n = len(values)
    average = sum(values) / n

    # 计算最小值、最大值
    min_val = min(values)
    max_val = max(values)

    # 计算标准差
    variance = sum((x - average) ** 2 for x in values) / n
    std_dev = variance ** 0.5

    return steps, average, min_val, max_val, std_dev


def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("用法：cfd_average_main.py <数据文件路径> [平均步数] [方法]")
        print("")
        print("参数说明:")
        print("  数据文件路径  - CFD 数据文件路径（必需）")
        print("  平均步数     - 后 N 步平均值（可选）")
        print("  方法         - RANS、DES 或 DDES，用于自动设置默认步数（可选）")
        print("")
        print("默认步数:")
        print("  RANS - 后 1000 步")
        print("  DES  - 后 5000 步")
        print("  DDES - 后 5000 步")
        print("")
        print("示例:")
        print("  cfd_average_main.py data.txt               # 默认 1000 步")
        print("  cfd_average_main.py data.txt 1000          # 指定 1000 步")
        print("  cfd_average_main.py data.txt rans          # RANS 方法，默认 1000 步")
        print("  cfd_average_main.py data.txt des           # DES 方法，默认 5000 步")
        print("  cfd_average_main.py data.txt ddes          # DDES 方法，默认 5000 步")
        print("  cfd_average_main.py data.txt 2000          # 指定 2000 步")
        print("")
        print("错误：缺少必需参数 - 数据文件路径")
        sys.exit(1)

    file_path = sys.argv[1]

    # 检查文件是否存在
    if not os.path.exists(file_path):
        print(f"错误：文件不存在 - {file_path}")
        print("")
        print("用法：cfd_average_main.py <数据文件路径> [平均步数] [方法]")
        print("示例：cfd_average_main.py data.txt rans")
        sys.exit(1)

    # 解析参数
    user_input = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else ""

    # 尝试解析为数字（步数）
    if len(sys.argv) >= 3:
        try:
            num_steps = int(sys.argv[2])
        except ValueError:
            # 不是数字，可能是方法名
            method = detect_method(" ".join(sys.argv[2:]))
            num_steps = get_default_steps(method)
    else:
        # 无参数，使用 RANS 默认值
        num_steps = get_default_steps("rans")

    steps, average, min_val, max_val, std_dev = calculate_average(file_path, num_steps)

    if average is None:
        print(f"错误：{min_val}")
        sys.exit(1)

    print(f"文件：{file_path}")
    print(f"平均步数：后 {num_steps} 步")
    print(f"数据范围：第 {int(steps[0])} 步 - 第 {int(steps[-1])} 步")
    print("-" * 50)
    print(f"平均值：{average:.6f}")
    print(f"最小值：{min_val:.6f}")
    print(f"最大值：{max_val:.6f}")
    print(f"标准差：{std_dev:.6f}")


if __name__ == "__main__":
    main()
