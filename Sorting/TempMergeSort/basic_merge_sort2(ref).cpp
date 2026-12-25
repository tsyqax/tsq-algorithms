template <typename T>
void basic_merge(vector<T>& arr, vector<T>& temp, int left, int mid, int end_idx) {
    int i = left;
    int j = mid;
    int k = left;

    while (i < mid && j < end_idx) {
        if (arr[i] <= arr[j]) {
            temp[k++] = arr[i++];
        } else {
            temp[k++] = arr[j++];
        }
    }
    while (i < mid) {
        temp[k++] = arr[i++];
    }
    while (j < end_idx) {
        temp[k++] = arr[j++];
    }
    for (int idx = left; idx < end_idx; ++idx) {
        arr[idx] = temp[idx];
    }
}

template <typename T>
void basic_merge_sort_rec(vector<T>& arr, vector<T>& temp, int left, int end_idx) {
    if (end_idx - left <= 1) return;
    int mid = (left + end_idx) / 2;
    basic_merge_sort_rec(arr, temp, left, mid);
    basic_merge_sort_rec(arr, temp, mid, end_idx);
    basic_merge(arr, temp, left, mid, end_idx);
}

template <typename T>
void basic_merge_sort(vector<T>& arr) {
    if (arr.size() <= 1) return;
    vector<T> temp(arr.size());
    basic_merge_sort_rec(arr, temp, 0, static_cast<int>(arr.size()));
}
