def tri_selection(tableau):
  n = len(tableau)
  for i in range(n):
    min_idx = i
    for j in range(i + 1, n):
      if tableau[j] < tableau[min_idx]:
        min_idx = j
    tableau[i], tableau[min_idx] = tableau[min_idx], tableau[i]
  return tableau

if __name__ == "__main__":
    lst_all = [[5, 2, 4, 8, 1, 3],
            [1, 2, 4, 8, 5, 3], 
            [1, 2, 4, 8, 5, 3],
            [1, 2, 3, 8, 5, 4],
            [1, 2, 3, 4, 5, 8],
            [1, 2, 3, 4, 5, 8]]
    
    for lst in lst_all:
        print(f"Tri_selection() : {lst} -> {tri_selection(lst)}")
        print(f"Sorted() : {lst} -> {sorted(lst)}")
        lst_sorted = lst.sort()
        print(f".sort() : {lst} -> {lst_sorted}\n")