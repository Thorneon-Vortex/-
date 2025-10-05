好的，我将为您完成这份《算法设计与分析》作业中的第 2、3、4、5 题。我会严格按照算法题的规范作答，包括**核心思想**、**伪代码**和**时间复杂度分析**。

---

### **2. 生产任务延迟分析问题 (19分)**

#### 核心思想

这是一个计数问题，要求计算满足特定不等式条件的数对 `(i, j)` 的数量。

1.  **问题转化**：
    给定的条件是 `s[i] - s[j] < a[i] - a[j] + δ`，其中 `1 ≤ i < j ≤ n`。
    为了便于处理，我们可以将与 `i` 相关的项和与 `j` 相关的项分开。对不等式进行移项，得到：
    `s[i] - a[i] < s[j] - a[j] + δ`

    令 `b[k] = s[k] - a[k]`，则不等式简化为：
    `b[i] < b[j] + δ`
    或者写成 `b[i] - δ < b[j]`。

    现在问题转化为：对于所有满足 `1 ≤ i < j ≤ n` 的数对 `(i, j)`，计算有多少对满足 `b[i] - δ < b[j]`。

2.  **分治策略**:
    直接用两层循环来统计，时间复杂度为 O(n²)，效率不高。我们可以借鉴“计算逆序对”的分治思想来解决这个问题。

    *   **分解 (Divide)**: 将数组 `b` 分成左右两半 `b[1..mid]` 和 `b[mid+1..n]`。
    *   **解决 (Conquer)**: 递归地计算：
        1.  完全位于**左半部分**的可接受延迟对数量。
        2.  完全位于**右半部分**的可接受延迟对数量。
    *   **合并 (Combine)**: 最关键的一步是计算**跨越**中点的可接受延迟对数量，即 `i` 在左半部分 `(1 ≤ i ≤ mid)`，`j` 在右半部分 `(mid+1 ≤ j ≤ n)` 的情况。

3.  **在合并步骤中高效统计**:
    在执行合并操作时，左右两个子数组 `b[low..mid]` 和 `b[mid+1..high]` 已经通过递归调用排好序了。这个**有序**的特性是高效统计的关键。

    我们遍历右半部分数组中的每一个元素 `b[j]`。对于每个 `b[j]`，我们需要在左半部分数组中找到有多少个 `b[i]` 满足 `b[i] < b[j] + δ`。

    由于左半部分数组 `b[low..mid]` 是有序的，我们可以使用**双指针**的方法。
    *   我们维护一个指针 `p` 指向左半部分数组。
    *   当我们遍历右半部分的 `b[j]` 时，我们向前移动指针 `p`，直到 `b[p]` 第一次不满足 `b[p] < b[j] + δ`。
    *   此时，对于当前的 `b[j]`，左半部分中从 `b[low]` 到 `b[p-1]` 的所有元素都满足条件。因此，有 `p - low` 个合法的 `i`。我们将这个数量累加到总数中。
    *   **重要观察**: 当我们处理右半部分的下一个元素 `b[j+1]` 时，由于 `b[j+1] ≥ b[j]`，所以 `b[j+1] + δ ≥ b[j] + δ`。这意味着之前对 `b[j]` 满足条件的 `b[i]`，对 `b[j+1]` 也一定满足。因此，指针 `p` **不需要重置**，只需从当前位置继续向后移动即可。
    *   这样，在一次合并操作中，遍历右半部分的指针和左半部分的指针 `p` 都只走过一次，统计跨界数对的时间是线性的 O(n)。

    最后，执行标准的归并操作，为上一层递归做好准备。

#### 伪代码

```
Algorithm CountAcceptableDelays(s, a, n, δ)
  Input: 开始时间数组 s[1..n], 完成时间数组 a[1..n], 任务数 n, 容忍度 δ
  Output: 可接受的延迟对数量

  // 1. 创建辅助数组 b
  b = new array of size n
  for k from 1 to n:
    b[k] = s[k] - a[k]

  // 2. 调用递归函数
  return MergeSortAndCountPairs(b, 1, n, δ)

Function MergeSortAndCountPairs(b, low, high, δ)
  // 基线条件
  if low >= high:
    return 0

  // 分解
  mid = floor((low + high) / 2)

  // 解决子问题
  count = MergeSortAndCountPairs(b, low, mid, δ) + MergeSortAndCountPairs(b, mid + 1, high, δ)

  // 合并与统计跨界数对
  p = low
  for j from mid + 1 to high:
    // 移动指针 p 找到满足 b[p] < b[j] + δ 的元素数量
    while p <= mid and b[p] < b[j] + δ:
      p++
    // 对于当前的 b[j]，左半部分中有 (p - low) 个 b[i] 满足条件
    count += (p - low)

  // 执行标准的归并排序操作 (此处省略)
  merge(b, low, mid, high)

  return count
```

#### 时间复杂度分析
*   **预处理**：创建数组 `b` 需要 O(n) 时间。
*   **分治算法**：该算法的结构与归并排序完全相同。其递推关系为 `T(n) = 2T(n/2) + O(n)`，其中 O(n) 是合并步骤中统计和归并的线性时间开销。
*   **总时间复杂度**：根据主定理，该递推式解得的时间复杂度为 **O(n log n)**。
*   **空间复杂度**：需要 O(n) 空间存储辅助数组 `b`，以及 O(n) 的额外空间用于归并操作。总空间复杂度为 **O(n)**。

---

### **3. 填数字问题 (20分)**
（这道题在之前的对话中已经详细解答过，这里再次整理）

#### 核心思想

暴力模拟的瓶颈在于每次操作都需要 O(n) 时间来查找最长最左的零值区间。为了优化，我们需要一个能够快速提供这个区间信息的数据结构。

1.  **数据结构选择**：**优先队列 (Priority Queue)** 是理想的选择。我们可以用它来存储所有当前连续为 0 的区间。
2.  **排序规则**：优先队列的排序规则必须严格遵循题目要求：
    *   **第一优先级**：按区间**长度**降序排列（长度越长，优先级越高）。
    *   **第二优先级**：如果长度相同，则按区间**起始位置**升序排列（起始位置越靠左，优先级越高）。
3.  **算法流程**：
    a. **初始化**：创建一个大小为 n 的结果数组 `A`，所有元素为 0。创建一个优先队列 `pq`。将代表整个数组的初始区间 `[1, n]` 放入队列。
    b. **循环操作**：进行 n 次循环，从 `i = 1` 到 `n`：
        i.  从优先队列中取出优先级最高的区间（即队首元素），记为 `[l, r]`。
        ii. 计算该区间的中点 `mid = ⌊(l + r) / 2⌋`，并在结果数组中赋值 `A[mid] = i`。
        iii. 原来的区间 `[l, r]` 因为 `mid` 位置被赋值而分裂。它会产生两个新的、更小的连续为 0 的子区间：`[l, mid - 1]` 和 `[mid + 1, r]`。
        iv. 将这两个新的、有效的（即长度大于0）子区间加入到优先队列中。队列会自动根据排序规则将它们放到合适的位置。
    c. **结束**：循环 n 次后，数组 `A` 就填充完毕了。

#### 伪代码

```
// 定义一个结构体来表示区间
Struct Interval
  start: integer
  end: integer
  length: integer

Algorithm FillNumbers(n)
  Input: 一个整数 n
  Output: n 次操作后的数组 A[1..n]

  // 1. 初始化
  A = new array of size n, initialized with 0s
  // 创建优先队列，自定义比较器
  // 比较规则: 1. 按 length 降序; 2. 若长度相等，按 start 升序
  pq = new PriorityQueue with custom comparator

  // 2. 将初始区间加入队列
  if n > 0:
    pq.add(new Interval(start=1, end=n, length=n))

  // 3. 进行 n 次操作
  for i from 1 to n:
    // 3.1 取出最优区间
    bestInterval = pq.poll()
    l = bestInterval.start
    r = bestInterval.end

    // 3.2 计算中点并赋值
    mid = floor((l + r) / 2)
    A[mid] = i

    // 3.3 将分裂出的新区间加入队列
    // 左侧子区间
    if mid - 1 >= l:
      pq.add(new Interval(start=l, end=mid-1, length=mid-l))
    // 右侧子区间
    if mid + 1 <= r:
      pq.add(new Interval(start=mid+1, end=r, length=r-mid))

  return A
```

#### 时间复杂度分析
*   **初始化**：O(n) 用于创建数组。
*   **主循环**：循环 `n` 次。
*   **循环内部操作**：每次循环执行一次优先队列的 `poll` (取出) 和最多两次 `add` (插入) 操作。优先队列中最多有 O(n) 个区间，因此单次操作的复杂度为 O(log n)。
*   **总时间复杂度**：`n * O(log n) =` **O(n log n)**。
*   **空间复杂度**：需要 O(n) 空间存储结果数组 `A`，以及 O(n) 空间存储优先队列中的区间。总空间复杂度为 **O(n)**。

---

### **4. 气温变化问题 (20分)**
（这道题在之前的对话中也已详细解答，这里再次整理）

#### 核心思想

这是一个关于**子数组和**在某个范围内计数的问题，可以高效地利用**前缀和**与**分治法**（或高级数据结构）解决。

1.  **转化为前缀和问题**：
    首先，预处理一个前缀和数组 `P`。令 `P[k] = ∑_{m=1}^{k} t[m]`，且 `P[0] = 0`。
    区间 `[i, j]` 的和为 `P[j] - P[i-1]`。
    条件 `L ≤ ∑_{k=i}^{j} t[k] ≤ U` 转换为 `L ≤ P[j] - P[i-1] ≤ U`。

2.  **建立不等式**:
    对于一个固定的右端点 `j`，我们需要寻找有多少个 `k = i-1` (其中 `0 ≤ k < j`) 满足 `P[j] - U ≤ P[k] ≤ P[j] - L`。

3.  **分治策略（基于归并排序）**:
    我们对前缀和数组 `P` 应用分治法。
    *   **分解 (Divide)**: 将数组 `P` 分成左右两半 `P[low..mid]` 和 `P[mid+1..high]`。
    *   **解决 (Conquer)**: 递归地计算完全位于左半部分和右半部分的有效区间数量。
    *   **合并 (Combine)**: 统计跨越中点的有效区间，即 `i-1` 在左半部分，`j` 在右半部分。当合并时，左右子数组均已有序。我们遍历右半部分的每个 `P[j]`，并利用**双指针**在有序的左半部分快速找到满足 `P[j] - U ≤ P[k] ≤ P[j] - L` 的 `P[k]` 的数量。由于单调性，双指针无需回溯，使得此步骤为线性时间 O(n)。

#### 伪代码

```
Algorithm CountValidIntervals(t, n, L, U)
  // 1. 计算前缀和数组
  P = new array of size n+1
  P[0] = 0
  for k from 1 to n:
    P[k] = P[k-1] + t[k]

  // 2. 调用递归函数
  return MergeSortAndCount(P, 0, n, L, U)

Function MergeSortAndCount(P, low, high, L, U)
  if low >= high:
    return 0

  mid = floor((low + high) / 2)
  count = MergeSortAndCount(P, low, mid, L, U) + MergeSortAndCount(P, mid + 1, high, L, U)

  // 统计跨界区间
  p1 = low, p2 = low
  for j from mid + 1 to high:
    while p1 <= mid and P[p1] < P[j] - U: p1++
    while p2 <= mid and P[p2] <= P[j] - L: p2++
    count += (p2 - p1)

  // 执行标准归并排序操作
  merge(P, low, mid, high)

  return count
```

#### 时间复杂度分析
*   **预处理**：计算前缀和需要 O(n)。
*   **分治算法**：递推关系为 `T(n) = 2T(n/2) + O(n)`，解得 `T(n) = O(n log n)`。
*   **总时间复杂度**: **O(n log n)**。
*   **空间复杂度**: **O(n)** 用于存储前缀和数组和归并排序的辅助空间。

---

### **5. 向量的最小和问题 (20分)**
（这道题在之前的对话中也已详细解答，这里再次整理）

#### 核心思想

1.  **问题简化与转化**：
    目标是最小化 `|v_i^{k1} + v_j^{k2}|`，等价于最小化其模长的平方 `|v_i^{k1} + v_j^{k2}|^2`。
    设 `v_i^{k1} = (x_i', y_i')` 和 `v_j^{k2} = (x_j', y_j')`。其中 `x_k' = ±x_k, y_k' = ±y_k`。
    我们需要最小化 `(x_i' + x_j')^2 + (y_i' + y_j')^2`。
    通过选择适当的符号，` (x_i' + x_j')^2` 的最小可能值是 `(|x_i| - |x_j|)^2`。同理，`y` 分量的最小值为 `(|y_i| - |y_j|)^2`。
    因此，对于任意一对 `v_i, v_j`，其和向量模长平方的最小值是 `(|x_i| - |x_j|)^2 + (|y_i| - |y_j|)^2`。

2.  **几何解释**：
    这个最小值表达式正好是两个“规范化”点 `p_i = (|x_i|, |y_i|)` 和 `p_j = (|x_j|, |y_j|)` 之间**欧几里得距离的平方**。
    所以，原问题被成功转化为经典的**平面最近点对问题 (Closest Pair of Points Problem)**。

3.  **分治算法求解**:
    平面最近点对问题可以通过一个 O(n log n) 的分治算法解决。
    *   **分解(Divide)**：将所有规范化点按 x 坐标排序，并从中间分割成左右两个点集。
    *   **解决(Conquer)**：递归地在左右两个子集中找到最近点对，得到最小距离 `d`。
    *   **合并(Combine)**：最近点对可能跨越左右两个子集。我们只需考虑一个以分割线为中心、宽度为 `2d` 的“条带区域”。对于条带中的每个点，只需检查其后有限个（常数个）y 坐标接近的点，看是否能找到更小的距离。

#### 伪代码

```
// --- 数据结构定义 ---
Struct Vector
  x: real
  y: real

Struct Point
  x: real
  y: real

// --- 主算法 ---
Algorithm MinimizeVectorSum(vectors, n)
  Input: n 个向量 v[1..n]
  Output: 最小的模长

  // 1. 创建规范化点集 P
  P = new list of n Points
  for i from 1 to n:
    P[i] = new Point(|vectors[i].x|, |vectors[i].y|)

  // 2. 调用分治算法求解最近点对的距离平方
  min_dist_sq = FindClosestPair(P, n)

  // 3. 返回最终结果
  return sqrt(min_dist_sq)


// --- 平面最近点对算法 (主入口) ---
Function FindClosestPair(P, n)
  Input: n 个点的列表 P
  Output: 最近点对的距离的平方

  // 1. 预排序: 将所有点按 x 坐标升序排列
  sort(P, by_x_coordinate)

  // 2. 调用递归函数开始分治过程
  return FindClosestPairRecursive(P, 1, n)


// --- 递归分治函数 ---
Function FindClosestPairRecursive(P, start, end)
  Input: 点集 P 的一个子集，由索引 [start, end] 定义
  Output: 该子集中最近点对的距离的平方

  // --- 基线条件: 如果点数很少，直接暴力计算 ---
  num_points = end - start + 1
  if num_points <= 3:
    return BruteForceClosest(P, start, end)

  // --- 1. 分解 (Divide) ---
  mid = floor((start + end) / 2)
  mid_point = P[mid]

  // --- 2. 解决 (Conquer) ---
  // 递归求解左半部分和右半部分的最近点对
  d_sq_left = FindClosestPairRecursive(P, start, mid)
  d_sq_right = FindClosestPairRecursive(P, mid + 1, end)

  min_d_sq = min(d_sq_left, d_sq_right)

  // --- 3. 合并 (Combine) ---
  // 创建一个列表来存储在中间条带区域的点
  strip = new list of Points
  // 找出所有 x 坐标与分割线距离小于 sqrt(min_d_sq) 的点
  for i from start to end:
    if (P[i].x - mid_point.x)^2 < min_d_sq:
      strip.add(P[i])

  // 在条带内寻找更近的点对
  min_d_sq = min(min_d_sq, FindClosestInStrip(strip))

  return min_d_sq


// --- 辅助函数：在条带区域中寻找最近点 ---
Function FindClosestInStrip(strip)
  Input: 一个点集 strip
  Output: strip 中最近点对的距离的平方

  min_d_sq_strip = infinity
  
  // 1. 将条带内的点按 y 坐标升序排序
  sort(strip, by_y_coordinate)

  // 2. 遍历条带内的点
  for i from 1 to strip.size():
    // 3. 对每个点，只检查其后有限个点
    // 优化：如果 y 坐标之差已经超过已知最小距离，则后续的点无需再比较
    for j from i + 1 to strip.size():
      if (strip[j].y - strip[i].y)^2 >= min_d_sq_strip:
        break // 剪枝
      
      dist_sq = DistanceSquared(strip[i], strip[j])
      min_d_sq_strip = min(min_d_sq_strip, dist_sq)

  return min_d_sq_strip


// --- 辅助函数：暴力求解小规模问题 ---
Function BruteForceClosest(P, start, end)
  min_d_sq = infinity
  for i from start to end:
    for j from i + 1 to end:
      dist_sq = DistanceSquared(P[i], P[j])
      min_d_sq = min(min_d_sq, dist_sq)
  return min_d_sq


// --- 辅助函数：计算两点距离的平方 ---
Function DistanceSquared(p1, p2)
  return (p1.x - p2.x)^2 + (p1.y - p2.y)^2
```

#### 时间复杂度分析
*   **规范化**：O(n)。
*   **分治算法**：平面最近点对问题的标准分治解法的时间复杂度为 **O(n log n)**。
*   **总时间复杂度**：**O(n log n)**。
*   **空间复杂度**：需要 O(n) 空间存储规范化点集和分治算法递归所需的空间。总空间复杂度为 **O(n)**。
