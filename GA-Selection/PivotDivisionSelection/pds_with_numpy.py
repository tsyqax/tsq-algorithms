import numpy as np

def pds_selection(fitness: np.ndarray, k: int, rng: np.random.Generator) -> np.ndarray:
	n = len(fitness)
	
	p0, p1 = int(rng.integers(n)), int(rng.integers(n))
	pivot_idx = p0 if fitness[p0] >= fitness[p1] else p1
	pivot_fit = fitness[pivot_idx]
	
	high_mask = fitness > pivot_fit
	high_mask[pivot_idx] = False
	
	low_mask = ~high_mask
	low_mask[pivot_idx] = False
	
	pop_high = np.flatnonzero(high_mask)
	pop_low = np.flatnonzero(low_mask)
	
	if len(pop_high) > len(pop_low):
		pop_low = np.append(pop_low, pivot_idx)
	else:
		pop_high = np.append(pop_high, pivot_idx)
	
	len_h, len_l = len(pop_high), len(pop_low)
	r = len_h / n
	P = min(0.90, 0.20 + 1.15 * r)
	
	high_number = int(k * P)
	low_number = k - high_number
	
	high_selected = pop_high[rng.integers(0, len_h, size=high_number)]
	low_selected = pop_low[rng.integers(0, len_l, size=low_number)]

	return np.concatenate([high_selected, low_selected])



def pds_multi_pivot_selection(fitness: np.ndarray, k: int, rng: np.random.Generator) -> np.ndarray:
	n = len(fitness)
	
	p0, p1 = int(rng.integers(n)), int(rng.integers(n))
	while p0 == p1:
		p1 = int(rng.integers(n))
		
	if fitness[p0] > fitness[p1]:
		p_low_idx, p_high_idx = p1, p0
	else:
		p_low_idx, p_high_idx = p0, p1
		
	p_low_fit = fitness[p_low_idx]
	p_high_fit = fitness[p_high_idx]
	
	is_high = fitness > p_high_fit
	is_low = fitness <= p_low_fit
	is_mid = ~(is_high | is_low)
	
	is_high[p_high_idx] = False
	is_low[p_low_idx] = False
	is_mid[p_high_idx] = False
	is_mid[p_low_idx] = False
	
	pop_high = np.flatnonzero(is_high)
	pop_mid = np.flatnonzero(is_mid)
	pop_low = np.flatnonzero(is_low)
	
	if len(pop_high) <= len(pop_mid):
		pop_high = np.append(pop_high, p_high_idx)
	else:
		pop_mid = np.append(pop_mid, p_high_idx)
		
	if len(pop_low) <= len(pop_mid):
		pop_low = np.append(pop_low, p_low_idx)
	else:
		pop_mid = np.append(pop_mid, p_low_idx)
		
	len_h, len_m, len_l = len(pop_high), len(pop_mid), len(pop_low)
	w_high = 0.72 * (len_h ** 0.5)
	w_mid  = 0.22 * (len_m ** 0.5)
	w_low  = 0.06 * (len_l ** 0.5)
	w_sum  = w_high + w_mid + w_low

	high_num = int(k * (w_high / w_sum))
	mid_num  = int(k * (w_mid / w_sum))
	low_num  = k - high_num - mid_num
	
	high_selected = pop_high[rng.integers(0, len_h, size=high_num)]
	mid_selected = pop_mid[rng.integers(0, len_m, size=mid_num)]
	low_selected = pop_low[rng.integers(0, len_l, size=low_num)]

	return np.concatenate([high_selected, mid_selected, low_selected])


	
