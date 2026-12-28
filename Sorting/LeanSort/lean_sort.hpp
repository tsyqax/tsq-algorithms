#include <cstdint>
#include <random>
#include <utility>

std::random_device rd;
uint64_t seed = (static_cast<uint64_t>(rd()) << 32) | rd();

template <typename T>
void _sort(vector<T>& arr, int low, int high, int depth, uint64_t seed) {
	int n = high - low + 1;
	if (n <= 24) {
		int i1 = low;
		int i2 = low + (n / 2);
		int i3 = high;

		int piv_idx = i1;
		if ((arr[i1] < arr[i2]) == (arr[i2] < arr[i3])) {
			piv_idx = i2;
		} else if ((arr[i1] < arr[i3]) == (arr[i3] < arr[i2])) {
			piv_idx = i3;
		}
		
		T pivot_val = arr[piv_idx];
		
		int i = low - 1;
		int j = high + 1;
		
		while (true) {
			i++;
			while (arr[i] < pivot_val && i < high) {
				i++;
			}
			
			j--;
			while (arr[j] > pivot_val && j > low) {
				j--;
			}
			
			if (i >= j) break;
			
			std::swap(arr[i], arr[j]);
		}

		for (int left = j - 1; left > low - 1; left--) {
			T key = arr[left];
			int k = left;
			
			while (k < j && arr[k+1] < key) {
				arr[k] = arr[k+1];
				k += 1;
			}
			if (k != left)
				arr[k] = key;
		}
		
		for (int right = j + 2; right < high + 1; right++) {
			T key = arr[right];
			int k = right;
			
			while (k > j + 1 && arr[k-1] > key) {
				arr[k] = arr[k-1];
				k -= 1;
			}
			
			if (k != right) {
				arr[k] = key;
			}
		}
		return;
	}

	// Hmp Plus (hmp_family.py)
	int mid = low + n / 2;
	int left_size = mid - low;
	int right_size = high - mid + 1;
	int q1 = low + n / 4;
	int q3 = high - n / 4;

	uint64_t s_folded = seed % ((n ^ depth) | 1);
	uint64_t t1 = (seed ^ n) + (q1 ^ depth);
	uint64_t t2 = (s_folded + depth) ^ (q3 + n);
	uint64_t h = (t1 ^ t2) + (low ^ high);

	uint64_t a1 = low + ((h ^ (q1 + n)) + (depth ^ q3)) % left_size;
	uint64_t a2 = low + ((h + (depth ^ n)) ^ (q1 + mid)) % left_size;
	uint64_t a3 = mid + ((h ^ (mid + depth)) + (q1 ^ n)) % right_size;
	uint64_t a4 = mid + (h + (q1 ^ depth) ^ (q3 + n) ^ a1) % right_size;
	uint64_t a5 = mid;
	
	if (arr[a1] > arr[a2])
		std::swap(a1, a2);
	
	if (arr[a3] > arr[a4])
		std::swap(a3, a4);

	if (arr[a1] > arr[a3]) {
		std::swap(a1, a3);
		std::swap(a2, a4);
	}

	a1 = a5;
	if (arr[a1] > arr[a2])
		std::swap(a1, a2);

	int piv_idx;
	if (arr[a1] > arr[a3])
		piv_idx = (arr[a1] < arr[a4]) ? a1 : a4;
	else
		piv_idx = (arr[a3] < arr[a2]) ? a3 : a2;

	T pivot = arr[piv_idx];
	
	// Dup Skip HP (dup_skip_hp.py)
	int i = low - 1;
	int j = high + 1;

	while (true) {
		i++;
		while (arr[i] < pivot)
			i++;

		j--;
		while (arr[j] > pivot)
			j--;

		if (i >= j) break;

		std::swap(arr[i], arr[j]);
	}
	
	while (j >= low && arr[j] == pivot)
		j--;
	while (i <= high and arr[i] == pivot)
		i++;

	depth++;
	
	if (j > low)
		_sort(arr, low, j, depth, seed);
	if (i < high)
		_sort(arr, i, high, depth, seed);
}


template <typename T>
void lean_sort(vector<T>& arr) {
	int n = arr.size();
	if (n > 1) {
		_sort(arr, 0, n - 1, 0, seed);
	}
}
