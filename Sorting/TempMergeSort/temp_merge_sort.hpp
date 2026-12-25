
template <typename T>
void sort2(vector<T>& arr, int left, int right);

template <typename T>
void temp_merge_sort(vector<T>& arr) {
	sort2(arr, 0, arr.size());
}

template <typename T>
void merge(vector<T>& arr, int left, int mid, int right) {
	int L = left;
	int R = mid;
	
	while (L < mid && arr[L] <= arr[R]) {
		L++;
		if (L == mid) return;
	}
	
	int cap = 8;
	vector<T> buf(cap);
	buf[0] = arr[L];
	arr[L] = arr[R];
	L++;
	R++;
	int head = 0;
	int tail = 1;
	int count = 1;
	
	while (L < mid) {
		if (count == 0) {
			if (!(R >= right || arr[L] <= arr[R])) {
				buf[tail] = arr[L];
				tail = (tail + 1) % cap;
				count = 1;
				arr[L] = arr[R];
				R++;
			}
		} else {
			if (R < right && arr[R] < buf[head]) {
				if (count == cap) {
					int new_cap = cap * 2;
					vector<T> new_buf(new_cap);
					for (int i = 0; i < count; ++i) {
						new_buf[i] = buf[(head + i) % cap];
					}
					buf = move(new_buf);
					head = 0;
					tail = count;
					cap = new_cap;
				}
				buf[tail] = arr[L];
				count += 1;
				arr[L] = arr[R];
				R += 1;
			} else {
				if (count < cap) {
					buf[tail] = arr[L];
					arr[L] = buf[head];
					head = (head + 1) % cap;
				} else {
					T val_T = buf[head];
					head = (head + 1) % cap;
					buf[tail] = arr[L];
					arr[L] = val_T;
				}
			}
			tail = (tail + 1) % cap;
		}
		L++;
	}
	
	int curr = mid;
	while (curr < right) {
		if (count == 0 && curr == R) break;
		if (curr < R) {
			if (count == 0) {
				arr[curr] = arr[R];
				R++;
			} else if (R >= right || buf[head] <= arr[R]) {
				arr[curr] = buf[head];
				head = (head + 1) % cap;
				count -= 1;
			} else {
				arr[curr] = arr[R];
				R += 1;
			}
		} else {
			if (arr[curr] >= buf[head]) {
				buf[tail] = arr[curr];
				arr[curr] = buf[head];
				head = (head + 1) % cap;
				tail = (tail + 1) % cap;
			}
			R++;
		}
		curr++;
	}
}			

template <typename T>
void sort2(vector<T>& arr, int left, int right) {
	if (right - left <= 1) return;
	int mid = (left + right) / 2;
	sort2(arr, left, mid);
	sort2(arr, mid, right);
	merge(arr, left, mid, right);
}
