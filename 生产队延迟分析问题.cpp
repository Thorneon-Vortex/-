#include <iostream>
#include <vector>

using namespace std;

// 使用 long long 来防止 cnt 溢出
long long merge(vector<int>& b, vector<int>& help, int l, int mid, int r, int delta);
long long mergeSortAndCount(vector<int>& b, vector<int>& help, int l, int r, int delta);

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int n;
    cin >> n;

    int delta;
    cin >> delta;

    vector<int> s(n), a(n), b(n);
    for (int i = 0; i < n; i++) {
        cin >> s[i];
    }
    for (int i = 0; i < n; i++) {
        cin >> a[i];
        b[i] = s[i] - a[i]; // 题目条件是 s[i]-a[i] < s[j]-a[j]+delta
    }

    // 辅助数组，避免在递归中重复创建
    vector<int> help(n); 
    long long result = mergeSortAndCount(b, help, 0, n - 1, delta);

    cout << result << endl;

    return 0;
}

long long mergeSortAndCount(vector<int>& b, vector<int>& help, int l, int r, int delta) {
    if (l >= r) return 0;

    int mid = l + (r - l) / 2;
    long long count = 0;
    count += mergeSortAndCount(b, help, l, mid, delta);
    count += mergeSortAndCount(b, help, mid + 1, r, delta);
    count += merge(b, help, l, mid, r, delta);
    return count;
}

long long merge(vector<int>& b, vector<int>& help, int l, int mid, int r, int delta) {
    long long count = 0;
    
    // --- 正确的计数逻辑 ---
    // i 指向左半部分，j 指向右半部分
    // 对于每个 j，我们找到满足 b[i] < b[j] + delta 的 i 的数量
    int i = l;
    for (int j = mid + 1; j <= r; ++j) {
        // 移动 i，直到找到第一个不满足条件的 b[i]
        // 即 b[i] >= b[j] + delta
        while (i <= mid && b[i] < b[j] + delta) {
            i++;
        }
        // 对于当前的 b[j]，从 b[l] 到 b[i-1] 的所有元素都满足条件
        // 数量为 i - l
        count += (i - l);
    }

    // --- 完整的标准归并逻辑 ---
    int p1 = l;       // 左半部分指针
    int p2 = mid + 1; // 右半部分指针
    int index = l;    // help 数组的写入指针

    while (p1 <= mid && p2 <= r) {
        if (b[p1] <= b[p2]) {
            help[index++] = b[p1++];
        } else {
            help[index++] = b[p2++];
        }
    }
    // 复制左边剩余的元素
    while (p1 <= mid) {
        help[index++] = b[p1++];
    }
    // 复制右边剩余的元素
    while (p2 <= r) {
        help[index++] = b[p2++];
    }

    // 将排序好的部分从 help 数组复制回原数组 b
    for (int k = l; k <= r; k++) {
        b[k] = help[k];
    }

    return count; // 返回本次合并产生的计数
}
