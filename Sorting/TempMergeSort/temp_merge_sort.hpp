constexpr int CAP = 64;

template <typename T>
struct RingChunk {
    T data[CAP];
    RingChunk* next;
};

template <typename T>
void merge(vector<T>& arr, int left, int mid, int right, RingChunk<T>*& pool) {
    int L = left, R = mid;
    while (L < mid && arr[L] <= arr[R]) {
        if (++L == mid) return;
    }

    if (!pool) {
        pool = new RingChunk<T>();
        pool->next = pool;
    }
    RingChunk<T> *head_chk = pool, *tail_chk = pool;

    head_chk->data[0] = arr[L];
    arr[L++] = arr[R++];
    int h_idx = 0, t_idx = 1, count = 1;

    while (L < mid) {
        if (count == 0) {
            if (R < right && arr[R] < arr[L]) {
                if (t_idx == CAP) {
                    tail_chk = head_chk = tail_chk->next;
                    t_idx = h_idx = 0;
                }
                tail_chk->data[t_idx++] = arr[L];
                arr[L] = arr[R++];
                count = 1;
            }
        } else {
            if (t_idx == CAP) {
                if (tail_chk->next == head_chk) tail_chk->next = new RingChunk<T>{.next = head_chk};
                tail_chk = tail_chk->next;
                t_idx = 0;
            }
            tail_chk->data[t_idx++] = arr[L];

            if (R < right && arr[R] < head_chk->data[h_idx]) {
                arr[L] = arr[R++];
                count++;
            } else {
                arr[L] = head_chk->data[h_idx];
                if (++h_idx == CAP) { h_idx = 0; head_chk = head_chk->next; }
            }
        }
        L++;
    }

    int curr = mid;
    while (curr < right && (count > 0 || curr < R)) {
        if (curr < R) {
            if (count == 0 || (R < right && arr[R] < head_chk->data[h_idx])) {
                arr[curr] = arr[R++];
            } else {
                arr[curr] = head_chk->data[h_idx];
                if (++h_idx == CAP) { h_idx = 0; head_chk = head_chk->next; }
                count--;
            }
        } else {
            if (arr[curr] >= head_chk->data[h_idx]) {
                if (t_idx == CAP) {
                    if (tail_chk->next == head_chk) tail_chk->next = new RingChunk<T>{.next = head_chk};
                    tail_chk = tail_chk->next;
                    t_idx = 0;
                }
                tail_chk->data[t_idx++] = arr[curr];
                arr[curr] = head_chk->data[h_idx];
                if (++h_idx == CAP) { h_idx = 0; head_chk = head_chk->next; }
            }
            R++;
        }
        curr++;
    }
}

template <typename T>
void sort2(vector<T>& arr, int left, int right, RingChunk<T>*& pool) {
    if (right - left <= 1) return;
    int mid = (left + right) / 2;
    sort2(arr, left, mid, pool);
    sort2(arr, mid, right, pool);
    merge(arr, left, mid, right, pool);
}

template <typename T>
void temp_merge_sort(vector<T>& arr) {
    RingChunk<T>* pool = nullptr;
    sort2(arr, 0, arr.size(), pool);
    if (pool) {
        RingChunk<T>* cur = pool->next;
        pool->next = nullptr;
        while (cur) {
            RingChunk<T>* nxt = cur->next;
            delete cur;
            cur = nxt;
        }
    }
}
