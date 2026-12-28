#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <functional>
#include <iomanip>
#include <iostream>
#include <new>
#include <numeric>
#include <random>
#include <sstream>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>
#include <deque>

using namespace std;

string get_os_info() {
#if defined(_WIN32)
    return "Windows (x64)";
#elif defined(__linux__)
    return "Linux";
#elif defined(__APPLE__)
    return "macOS";
#else
    return "Unknown OS";
#endif
}

class TrackedInt {
public:
    static uint64_t comparisons;
    static uint64_t writes;
    int val;

    static void reset() {
        comparisons = 0;
        writes = 0;
    }

    TrackedInt() : val(0) {}
    explicit TrackedInt(int v) : val(v) {}

    TrackedInt(const TrackedInt& other) : val(other.val) { ++writes; }
    TrackedInt(TrackedInt&& other) noexcept : val(other.val) { ++writes; }

    TrackedInt& operator=(const TrackedInt& other) {
        ++writes;
        val = other.val;
        return *this;
    }

    TrackedInt& operator=(TrackedInt&& other) noexcept {
        ++writes;
        val = other.val;
        return *this;
    }

    bool operator<(const TrackedInt& other) const {
        ++comparisons;
        return val < other.val;
    }

    bool operator<=(const TrackedInt& other) const {
        ++comparisons;
        return val <= other.val;
    }

    bool operator>(const TrackedInt& other) const {
        ++comparisons;
        return val > other.val;
    }

    bool operator>=(const TrackedInt& other) const {
        ++comparisons;
        return val >= other.val;
    }

    bool operator==(const TrackedInt& other) const {
		++comparisons;
	    return val == other.val;
    }
};

uint64_t TrackedInt::comparisons = 0;
uint64_t TrackedInt::writes = 0;

struct MemTracker {
    static size_t current_bytes;
    static size_t peak_bytes;

    static void reset() {
        current_bytes = 0;
        peak_bytes = 0;
    }

    static void alloc(size_t bytes) {
        current_bytes += bytes;
        if (current_bytes > peak_bytes) peak_bytes = current_bytes;
    }

    static void free(size_t bytes) {
        current_bytes -= bytes;
    }
};

size_t MemTracker::current_bytes = 0;
size_t MemTracker::peak_bytes = 0;

void* operator new(size_t size) {
    if (size == 0) size = 1;
    size_t total = size + sizeof(size_t);
    void* raw = malloc(total);
    if (!raw) throw bad_alloc();

    *static_cast<size_t*>(raw) = size;
    MemTracker::alloc(size);
    return static_cast<char*>(raw) + sizeof(size_t);
}

void operator delete(void* ptr) noexcept {
    if (!ptr) return;
    void* raw = static_cast<char*>(ptr) - sizeof(size_t);
    size_t size = *static_cast<size_t*>(raw);
    MemTracker::free(size);
    free(raw);
}

void operator delete(void* ptr, size_t) noexcept {
    operator delete(ptr);
}

vector<int> generate_data(int n, const string& pattern, uint32_t seed = 42) {
    mt19937 rng(seed);
    vector<int> arr;
    arr.reserve(n);

    if (pattern == "Random") {
        uniform_int_distribution<int> dist(0, n * 10);
        for (int i = 0; i < n; ++i) {
            arr.push_back(dist(rng));
        }
    } else if (pattern == "Sorted") {
        for (int i = 0; i < n; ++i) {
            arr.push_back(i);
        }
    } else if (pattern == "Reversed") {
        for (int i = n - 1; i >= 0; --i) {
            arr.push_back(i);
        }
    } else if (pattern == "NearlySorted") {
        for (int i = 0; i < n; ++i) {
            arr.push_back(i);
        }
        uniform_int_distribution<int> dist(0, n - 1);
        int swaps = max(1, n / 100);
        for (int s = 0; s < swaps; ++s) {
            swap(arr[dist(rng)], arr[dist(rng)]);
        }
    } else if (pattern == "ManyDups") {
        uniform_int_distribution<int> dist(0, 9);
        for (int i = 0; i < n; ++i) {
            arr.push_back(dist(rng));
        }
    } else if (pattern == "Sawtooth") {
        int wave = max(1, n / 10);
        for (int i = 0; i < n; ++i) {
            arr.push_back(i % wave);
        }
    } else {
        throw invalid_argument("Unknown pattern: " + pattern);
    }

    return arr;
}

struct MeasureResult {
    double med_ms;
    uint64_t comps;
    uint64_t writes;
    double peak_kb;
};

template <typename SortTrackedFn, typename SortRawFn>
MeasureResult measure_case(SortTrackedFn sort_tracked, SortRawFn sort_raw, const vector<int>& raw_data, int runs) {
    vector<int> expected = raw_data;
    sort(expected.begin(), expected.end());

    vector<TrackedInt> tracked;
    tracked.reserve(raw_data.size());
    for (int x : raw_data) {
        tracked.emplace_back(x);
    }

    TrackedInt::reset();
    MemTracker::reset();
    sort_tracked(tracked);
    double peak_kb = static_cast<double>(MemTracker::peak_bytes) / 1024.0;

    for (size_t i = 0; i < tracked.size(); ++i) {
        if (tracked[i].val != expected[i]) {
            throw runtime_error("Sorting mismatch (N=" + to_string(raw_data.size()) + ")");
        }
    }

    uint64_t comps = TrackedInt::comparisons;
    uint64_t writes = TrackedInt::writes;

    vector<int> warmup = raw_data;
    sort_raw(warmup);

    vector<double> times_ms;
    times_ms.reserve(runs);

    for (int r = 0; r < runs; ++r) {
        vector<int> arr_copy = raw_data;
        auto t0 = chrono::high_resolution_clock::now();
        sort_raw(arr_copy);
        auto t1 = chrono::high_resolution_clock::now();

        chrono::duration<double, milli> elapsed = t1 - t0;
        times_ms.push_back(elapsed.count());
    }

    sort(times_ms.begin(), times_ms.end());
    double med_ms = (runs % 2 == 1)
        ? times_ms[runs / 2]
        : (times_ms[runs / 2 - 1] + times_ms[runs / 2]) / 2.0;

    return {med_ms, comps, writes, peak_kb};
}

string format_commas(uint64_t val) {
    string s = to_string(val);
    int n = static_cast<int>(s.length()) - 3;
    while (n > 0) {
        s.insert(n, ",");
        n -= 3;
    }
    return s;
}

string calc_order(int prev_n, uint64_t prev_ops, int n, uint64_t ops) {
    if (prev_n > 0 && prev_ops > 0 && ops > 0) {
        double k = log(static_cast<double>(ops) / prev_ops) / log(static_cast<double>(n) / prev_n);
        ostringstream oss;
        oss << "O(N^" << fixed << setprecision(2) << k << ")";
        return oss.str();
    }
    return "-";
}

template <typename SortTrackedFn, typename SortRawFn>
void run_benchmark(const string& name, SortTrackedFn sort_tracked, SortRawFn sort_raw,
                   const vector<int>& sizes, int runs = 5, uint32_t seed = 42) {
    if (sizes.empty()) {
        throw invalid_argument("sizes list cannot be empty.");
    }

    int mid_n = sizes[(sizes.size() - 1) / 2];
    vector<string> edge_patterns = {"Sorted", "Reversed", "NearlySorted", "ManyDups", "Sawtooth"};

    cout << "=== Sorting Benchmark  (" << name << ") ===\n";
    cout << "OS      : " << get_os_info() << "\n";
    cout << "CPU     : Cores: " << thread::hardware_concurrency() << "\n";
    cout << "Compiler: GCC " << __VERSION__ << "\n";
    cout << "Config  : Seed=" << seed << ", Runs=" << runs << "\n";
	cout << "ElemSize: Tracked=" << sizeof(TrackedInt) << "B, Raw=" << sizeof(int) << "B\n\n";

    cout << ">>> [1] Random Scaling & Complexity <<<\n";
    cout << setw(6) << "N" << " | "
         << setw(10) << "Time(ms)" << " | "
         << setw(12) << "Comparisons" << " | "
         << setw(11) << "Writes" << " | "
         << setw(7) << "Mem(KB)" << " | "
         << setw(10) << "Cmp O(N^k)" << " | "
         << setw(10) << "Wrt O(N^k)" << "\n";
    cout << string(84, '-') << "\n";

    int prev_n = 0;
    uint64_t prev_comps = 0;
    uint64_t prev_writes = 0;

    for (int n : sizes) {
        vector<int> raw_data = generate_data(n, "Random", seed);
        auto res = measure_case(sort_tracked, sort_raw, raw_data, runs);

        string cmp_order = calc_order(prev_n, prev_comps, n, res.comps);
        string wrt_order = calc_order(prev_n, prev_writes, n, res.writes);

        cout << setw(6) << n << " | "
             << setw(10) << fixed << setprecision(3) << res.med_ms << " | "
             << setw(12) << format_commas(res.comps) << " | "
             << setw(11) << format_commas(res.writes) << " | "
             << setw(7) << fixed << setprecision(1) << res.peak_kb << " | "
             << setw(10) << cmp_order << " | "
             << setw(10) << wrt_order << "\n";

        prev_n = n;
        prev_comps = res.comps;
        prev_writes = res.writes;
    }

    cout << "\n>>> [2] Edge Patterns (Fixed N = " << mid_n << ") <<<\n";
    cout << left << setw(14) << "Pattern" << right << " | "
         << setw(10) << "Time(ms)" << " | "
         << setw(12) << "Comparisons" << " | "
         << setw(11) << "Writes" << " | "
         << setw(7) << "Mem(KB)" << "\n";
    cout << string(66, '-') << "\n";

    for (const string& pat : edge_patterns) {
        vector<int> raw_data = generate_data(mid_n, pat, seed);
        auto res = measure_case(sort_tracked, sort_raw, raw_data, runs);

        cout << left << setw(14) << pat << right << " | "
             << setw(10) << fixed << setprecision(3) << res.med_ms << " | "
             << setw(12) << format_commas(res.comps) << " | "
             << setw(11) << format_commas(res.writes) << " | "
             << setw(7) << fixed << setprecision(1) << res.peak_kb << "\n";
    }
}

template <typename T>
void std_stable_sort(vector<T>& arr) {
    stable_sort(arr.begin(), arr.end());
}

template <typename T>
void std_sort(vector<T>& arr) {
    sort(arr.begin(), arr.end());
}

#define TARGET_SORT something

#define STR_HELPER(x) #x
#define STR(x) STR_HELPER(x)

int main() {
    vector<int> sizes = {100, 1000, 10000, 100000};
    run_benchmark(STR(TARGET_SORT), TARGET_SORT<TrackedInt>, TARGET_SORT<int>, sizes, 5, 42);
    return 0;
}
