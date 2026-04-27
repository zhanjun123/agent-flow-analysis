"""
能耗降低率计算器
根据风阻降低率和车速计算每公里能耗降低率
"""

import math

# 风阻降低率对应的函数参数：y = a * ln(x) + b
# 其中 x 是车速 (km/h)，y 是每公里能耗降低率 (%)
COEFFICIENTS = {
    5:  {"a": 2.21,  "b": -6.73},
    10: {"a": 4.33,  "b": -12.73},
    15: {"a": 6.72,  "b": -19.56},
    20: {"a": 8.28,  "b": -23.19},
    25: {"a": 10.92, "b": -31.16},
    30: {"a": 12.56, "b": -35.35},
    35: {"a": 13.89, "b": -38.20},
}

SUPPORTED_DRAG_REDUCTIONS = list(COEFFICIENTS.keys())
SPEED_RANGE = (20, 100)  # 速度范围 (km/h)


def calculate_energy_reduction(drag_reduction: float, speed: float) -> float:
    """
    计算每公里能耗降低率

    参数:
        drag_reduction: 风阻降低率 (%)，支持 5, 10, 15, 20, 25, 30, 35
        speed: 车速 (km/h)，范围 20-100

    返回:
        每公里能耗降低率 (%)

    公式: y = a * ln(speed) + b
    """
    if drag_reduction not in COEFFICIENTS:
        raise ValueError(
            f"不支持的风阻降低率：{drag_reduction}%\n"
            f"支持的风阻降低率：{SUPPORTED_DRAG_REDUCTIONS}%"
        )

    if not SPEED_RANGE[0] <= speed <= SPEED_RANGE[1]:
        raise ValueError(
            f"车速 {speed} km/h 超出有效范围 {SPEED_RANGE[0]}-{SPEED_RANGE[1]} km/h"
        )

    a, b = COEFFICIENTS[drag_reduction]["a"], COEFFICIENTS[drag_reduction]["b"]
    return a * math.log(speed) + b


def get_formula(drag_reduction: float) -> str:
    """获取指定风阻降低率对应的计算公式"""
    if drag_reduction not in COEFFICIENTS:
        raise ValueError(f"不支持的风阻降低率：{drag_reduction}%")

    a, b = COEFFICIENTS[drag_reduction]["a"], COEFFICIENTS[drag_reduction]["b"]
    b_sign = "-" if b < 0 else "+"
    return f"y = {a} × ln(x) {b_sign} {abs(b)}"


if __name__ == "__main__":
    # 示例：计算风阻降低 5%，车速 70 km/h 时的能耗降低率
    drag = 5
    speed = 70
    result = calculate_energy_reduction(drag, speed)
    print(f"风阻降低 {drag}%，车速 {speed} km/h")
    print(f"公式：{get_formula(drag)}")
    print(f"每公里能耗降低率：{result:.2f}%")
