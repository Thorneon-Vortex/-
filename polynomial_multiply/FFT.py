import cmath


# -----------------------------------------------------------------------------
# 1. 精炼的统一 FFT/IFFT 函数
# -----------------------------------------------------------------------------
def fft(a, inverse=False):
    """
    计算系数/点值列表 a 的快速傅里叶变换。

    Args:
        a (list): 系数或点值的列表，长度必须是 2 的整数次幂。
        inverse (bool): 若为 True，则计算逆变换的核心部分。

    Returns:
        list: 变换后的结果列表。
    """
    n = len(a)

    # 递归基准情形
    if n == 1:
        return a

    # 按奇偶下标拆分
    a_even = a[0::2]
    a_odd = a[1::2]

    # 递归调用，并将 inverse 标志传递下去
    y_even = fft(a_even, inverse)
    y_odd = fft(a_odd, inverse)

    # 合并结果
    y = [0] * n
    # 根据 inverse 标志决定旋转因子的符号
    sign = -1 if inverse else 1

    for k in range(n // 2):
        # 唯一的区别就在于这里的 sign
        omega_k = cmath.exp(sign * 2j * cmath.pi * k / n)
        t = omega_k * y_odd[k]
        y[k] = y_even[k] + t
        y[k + n // 2] = y_even[k] - t

    return y


# -----------------------------------------------------------------------------
# 2. 多项式乘法主函数（调用新的 fft 函数）
# -----------------------------------------------------------------------------
def polynomial_multiply(p1, p2):
    """
    使用统一的 FFT 函数计算两个多项式 p1 和 p2 的乘积。
    """
    # 确定 FFT 需要的长度 (大于等于 n1+n2-1 的最小 2 的幂)
    result_len = len(p1) + len(p2) - 1
    fft_len = 1
    while fft_len < result_len:
        fft_len <<= 1  # 位运算，等效于 fft_len *= 2

    # 补零
    p1_padded = p1 + [0] * (fft_len - len(p1))
    p2_padded = p2 + [0] * (fft_len - len(p2))

    # 步骤 1: 正向 FFT (默认 inverse=False)
    y1 = fft(p1_padded)
    y2 = fft(p2_padded)

    # 步骤 2: 点值乘法
    y_prod = [y1[i] * y2[i] for i in range(fft_len)]

    # 步骤 3: 逆向 FFT (设置 inverse=True)
    coeffs_complex = fft(y_prod, inverse=True)

    # IFFT 的结果需要除以 n 并取整
    result_coeffs = [round(c.real / fft_len) for c in coeffs_complex]

    # 返回有效长度的结果
    return result_coeffs[:result_len]


# -----------------------------------------------------------------------------
# 3. 示例与验证 (与之前完全相同)
# -----------------------------------------------------------------------------
if __name__ == '__main__':
    # 示例 1: A(x) = 1 + 2x, B(x) = 3 + 4x -> 3 + 10x + 8x²
    poly_a = [1, 2]
    poly_b = [3, 4]
    product1 = polynomial_multiply(poly_a, poly_b)

    print("--- 示例 1 ---")
    print(f"多项式 A(x) 的系数: {poly_a}")
    print(f"多项式 B(x) 的系数: {poly_b}")
    print(f"计算出的乘积系数: {product1}")
    print(f"预期的乘积系数: [3, 10, 8]\n")

    # 示例 2: C(x) = 2 - x + 5x², D(x) = 1 + 2x - 3x² -> 2 + 3x - 3x² + 13x³ - 15x⁴
    poly_c = [2, -1, 5]
    poly_d = [1, 2, -3]
    product2 = polynomial_multiply(poly_c, poly_d)

    print("--- 示例 2 ---")
    print(f"多项式 C(x) 的系数: {poly_c}")
    print(f"多项式 D(x) 的系数: {poly_d}")
    print(f"计算出的乘积系数: {product2}")
    print(f"预期的乘积系数: [2, 3, -3, 13, -15]\n")