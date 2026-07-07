### 1. Numpy kitabxanasını np kimi yukleyin  və versiyasını yoxlayın
import numpy as np
print(np.__version__)

### 2. 0-dan 9-a qədər olan rəqəmlərdən ibarət 1D array yaradın. (Numpy kitaxanasini  arange adin bir method var onun kömeyi ile)
np.arange(10)

### 3. 3×3 ölçülü, bütün elementləri True olan bir array  yaradın.
np.full((3, 3), True, dtype=bool)

### 4 Verilmiş array-da bütün tək rəqəmləri çıxarın.
arr = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
odd_numbers= arr[arr % 2 != 0]
print(odd_numbers)

### 4 Tək rəqəmləri -1 ilə əvəz edin
arr = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
arr[arr % 2 == 1] = -1
print(arr)

### 5 Verilmiş array-dan yalnız müsbət və cüt rəqəmləri çıxarın, nəticəni tərsinə çevirərək ekrana göstərin.
arr = np.array([-10, -2, 0, 3, 4, 8, 15, -5, 12, 20])
positive_even = arr[(arr>0) & (arr%2 == 0)]
print(positive_even[::-1])

### 6 Verilmiş array-dan  yalnız cüt indekslərdə yerləşən elementləri çıxarın və onların cəmini hesablayın.
arr = np.array([1, 3, 5, 7, 9, 11, 13, 15])
even_index = arr[::2]
result = sum(even_index)
print('elementlər:', even_index)
print('cəmi:', result)

### 7  1-dən 20-yə qədər rəqəmlərdən ibarət array yaradın, sonra yalnız 5-ə və ya 7-yə bölünən rəqəmləri saxlayaraq yeni massiv yaradın.
arr = np.arange(1, 21)
new_array = arr[(arr % 5 == 0) | (arr % 7 == 0)]
print(new_array)