# Learn NumPy in 1 Hour — Complete Study Notes

> **Credit & Attribution**
>
> * **Original Tutorial:** [Learn NumPy in 1 hour! — YouTube](https://youtu.be/VXU4LSAQDSc)
> * **Creator:** **Bro Code** (`@BroCodez`)
> * **Study Notes Compiled By:** Robin Glory (Personal Learning Log)
> * **Note:** ဒီမှတ်စုတွေဟာ Bro Code ရဲ့ NumPy 1-hour သင်ခန်းစာကို လေ့လာရင်း ကိုယ်တိုင်ပြန်နွှေးဖို့နဲ့ Machine Learning (Week 2 Vectorization) အတွက် အခြေခံခိုင်မာအောင် မြန်မာလို ပြန်လည်စုစည်းထားခြင်း ဖြစ်ပါတယ်။

---

## ၁။ NumPy Intro & Setup

**NumPy (Numerical Python)** ဟာ Python မှာ သိပ္ပံနဲ့ သင်္ချာဆိုင်ရာ တွက်ချက်မှုတွေ လုပ်ဖို့ အခြေခံအကျဆုံး Library ဖြစ်ပါတယ်။

* **ဘာလို့ သုံးတာလဲ:** ရိုးရိုး Python `list` တွေထက် အဆပေါင်းများစွာ ပိုမြန်ပြီး Memory သုံးစွဲမှုလည်း ပိုသက်သာပါတယ် (အတွင်းပိုင်းမှာ C language နဲ့ ရေးထားလို့ပါ)။
* **PyTorch / TensorFlow နဲ့ ဆက်နွှယ်မှု:** PyTorch ထဲက Tensor တွေရဲ့ `.shape`, indexing, slicing နဲ့ broadcasting သဘောတရားတွေ အားလုံးက NumPy ကနေ တိုက်ရိုက်ဆင်းသက်လာတာ ဖြစ်ပါတယ်။

### Install & Import

```bash
pip install numpy
```

```python
import numpy as np

print(np.__version__)
```

### Python List vs. NumPy Array

```python
my_list = [1, 2, 3, 4]
my_list = my_list * 2      # [1, 2, 3, 4, 1, 2, 3, 4] (Element တွေကို ထပ်ပွားလိုက်တာ)

array = np.array([1, 2, 3, 4])
array = array * 2          # [2 4 6 8] (Element တစ်ခုချင်းစီကို 2 နဲ့ မြှောက်လိုက်တာ)

print(type(array))         # <class 'numpy.ndarray'>
```

---

## ၂။ Multidimensional Arrays

NumPy array တွေကို Dimension အမျိုးမျိုးနဲ့ တည်ဆောက်နိုင်ပါတယ်။

* **0D Array (Scalar):** ကိန်းဂဏန်းတစ်လုံးတည်း
* **1D Array (Vector):** အတန်းလိုက် စာရင်း
* **2D Array (Matrix):** Row နဲ့ Column ပါတဲ့ ဇယား
* **3D Array (Tensor):** 2D Array တွေကို ထပ်ဆင့်စုစည်းထားတာ

```python
# 0D Array
arr_0d = np.array('A')

# 1D Array
arr_1d = np.array(['A', 'B', 'C'])

# 2D Array
arr_2d = np.array([['A', 'B', 'C'],
                   ['D', 'E', 'F'],
                   ['G', 'H', 'I']])

# 3D Array
arr_3d = np.array([[['A', 'B', 'C'], ['D', 'E', 'F']],
                   [['G', 'H', 'I'], ['J', 'K', 'L']]])
```

### အရေးကြီးသော Attributes များ

```python
print(arr_3d.ndim)   # 3 (Dimension အရေအတွက်)
print(arr_3d.shape)  # (2, 2, 3) -> (layer, row, column)
```

### Multidimensional Indexing

```python
# Chain indexing (အဆင့်ဆင့် ခေါ်ယူခြင်း)
print(arr_3d[0][0][1])    # 'B'

# Multidimensional indexing (ပိုမြန်ပြီး NumPy မှာ သုံးလေ့ရှိတဲ့ ပုံစံ)
print(arr_3d[0, 0, 1])    # 'B'

# စကားလုံး စုစည်းထုတ်ယူခြင်း နမူနာ
word = arr_3d[0, 0, 0] + arr_3d[1, 1, 0] + arr_3d[0, 1, 2]  # 'AJF'
```

---

## ၃။ Slicing

Array ထဲက လိုချင်တဲ့ အပိုင်းအစ (Rows / Columns) တွေကို ဖြတ်ထုတ်ယူတာ ဖြစ်ပါတယ်။

**ပုံစံ:** `array[start:end:step]` *(မှတ်ချက်: `end` index ကို မပါဝင်ဘဲ အဲဒီရှေ့အထိပဲ ယူပါတယ်)*

```python
array = np.array([[1, 2, 3, 4],
                  [5, 6, 7, 8],
                  [9, 10, 11, 12],
                  [13, 14, 15, 16]])
```

### Row Slicing

```python
print(array[0])        # ပထမ Row: [1 2 3 4]
print(array[-1])       # နောက်ဆုံး Row: [13 14 15 16]
print(array[0:3])      # Row 0 ကနေ Row 2 အထိ
print(array[0:4:2])    # Row 0 နဲ့ Row 2 (တစ်ကြောင်းကျော်)
print(array[::-1])     # Row အားလုံးကို ပြောင်းပြန်လှန်ခြင်း
```

### Column Slicing

```python
print(array[:, 0])     # Row အားလုံးရဲ့ Column 0: [1 5 9 13]
print(array[:, -1])    # နောက်ဆုံး Column: [4 8 12 16]
print(array[:, 0:3])   # Column 0, 1, 2 အားလုံး
print(array[:, ::2])   # Column တစ်ခုကျော်စီ
print(array[:, ::-1])  # Column တွေကို ပြောင်းပြန်လှန်ခြင်း
```

### Row ရော Column ပါ တွဲဖြတ်ထုတ်ခြင်း

```python
print(array[0:2, 0:2])  # ဘယ်ဘက်အပေါ် 2x2 ကွက်
print(array[0:2, 2:])   # ညာဘက်အပေါ် 2x2 ကွက်
print(array[2:, 0:2])   # ဘယ်ဘက်အောက် 2x2 ကွက်
print(array[2:, 2:])    # ညာဘက်အောက် 2x2 ကွက်
```

---

## ၄။ Arithmetic Operations

NumPy မှာ `for` loop မလိုဘဲ array တစ်ခုလုံးပေါ် တိုက်ရိုက် တွက်ချက်နိုင်ပါတယ်။

### Scalar Arithmetic

```python
array = np.array([1, 2, 3])

print(array + 1)   # [2 3 4]
print(array - 2)   # [-1 0 1]
print(array * 3)   # [3 6 9]
print(array / 4)   # [0.25 0.5 0.75]
print(array ** 5)  # [1 32 243]
```

### Vectorized Math Functions

```python
array = np.array([1.01, 2.5, 3.99])

print(np.sqrt(array))   # နှစ်ထပ်ကိန်းရင်း
print(np.round(array))  # အနီးဆုံးကိန်းပြည့် ယူခြင်း
print(np.floor(array))  # အောက်ကိန်းပြည့် ယူခြင်း
print(np.ceil(array))   # အပေါ်ကိန်းပြည့် ယူခြင်း
print(np.pi)            # 3.141592653589793

# လက်တွေ့ နမူနာ: စက်ဝိုင်းဧရိယာ ရှာခြင်း (A = pi * r^2)
radii = np.array([1, 2, 3])
print(np.pi * radii ** 2)
```

### Element-wise Arithmetic

Array နှစ်ခုရဲ့ သက်ဆိုင်ရာ နေရာတူ Element အချင်းချင်း တွက်ချက်ခြင်း ဖြစ်ပါတယ်။

```python
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

print(arr1 + arr2)   # [5 7 9]
print(arr1 - arr2)   # [-3 -3 -3]
print(arr1 * arr2)   # [4 10 18]
print(arr1 / arr2)   # [0.25 0.4 0.5]
print(arr1 ** arr2)  # [1 32 729]
```

### Comparison Operators

```python
scores = np.array([91, 55, 100, 73, 82, 64])

print(scores == 100)        # [False False True False False False]
print(scores >= 60)         # [True False True True True True]
print(scores < 60)          # [False True False False False False]

# အခြေအနေ ကိုက်ညီတဲ့ တန်ဖိုးတွေကို ပြောင်းလဲခြင်း
scores[scores < 60] = 0
print(scores)               # [91 0 100 73 82 64]
```

---

## ၅။ Broadcasting

**Broadcasting** ဆိုတာ `.shape` မတူတဲ့ Array နှစ်ခုကို တွက်ချက်တဲ့အခါ သေးတဲ့ Array ကို ကြီးတဲ့ Array ရဲ့ ပုံစံအတိုင်း အလိုအလျောက် ဆန့်ထုတ် (virtually expand) ပြီး တွက်ချက်ပေးတဲ့ စနစ်ဖြစ်ပါတယ်။

### Broadcasting စည်းမျဉ်း ၂ ချက်

Dimension တွေကို ညာဘက်ကနေ ဘယ်ဘက်သို့ ယှဉ်ကြည့်တဲ့အခါ အောက်ပါအချက်တစ်ခုခု ကိုက်ညီမှသာ Broadcast လုပ်လို့ ရပါတယ်-

1. Dimension နှစ်ခု တန်ဖိုး **တူညီနေရမည်**၊ သို့မဟုတ်
2. တစ်ခုက **`1`** ဖြစ်နေရမည်။

```python
arr1 = np.array([[1, 2, 3, 4]])              # shape: (1, 4)
arr2 = np.array([[1], [2], [3], [4]])        # shape: (4, 1)

# shape (1, 4) နဲ့ (4, 1) ဖြစ်လို့ (4, 4) အလီဇယားအဖြစ် Broadcast လုပ်နိုင်ပါတယ်
print(arr1 * arr2)
```

> **အရေးကြီးသော မှတ်ချက် (Element-wise `*` vs. Matrix Multiplication `@`):** NumPy မှာ `*` နဲ့ မြှောက်ရင် Linear Algebra ထဲက Matrix Multiplication မဟုတ်ဘဲ နေရာတူ Element အချင်းချင်းပဲ မြှောက်တာပါ။ တကယ့် **Matrix Multiplication / Dot Product** လုပ်ချင်ရင် **`arr1 @ arr2`** သို့မဟုတ် **`np.dot(arr1, arr2)`** ကို သုံးရပါမယ်။

---

## ၆။ Aggregate Functions

Data တွေကို အနှစ်ချုပ် (Summarize) ပြီး တန်ဖိုးတစ်ခုတည်း ထုတ်ပေးတဲ့ Function တွေ ဖြစ်ပါတယ်။

```python
array = np.array([[1, 2, 3, 4, 5],
                  [6, 7, 8, 9, 10]])

print(np.sum(array))     # 55 (စုစုပေါင်း ပေါင်းလဒ်)
print(np.mean(array))    # 5.5 (ပျမ်းမျှတန်ဖိုး)
print(np.std(array))     # 2.872... (Standard Deviation)
print(np.var(array))     # 8.25 (Variance)
print(np.min(array))     # 1 (အနည်းဆုံးတန်ဖိုး)
print(np.max(array))     # 10 (အများဆုံးတန်ဖိုး)
print(np.argmin(array))  # 0 (အနည်းဆုံးတန်ဖိုးရဲ့ Index)
print(np.argmax(array))  # 9 (အများဆုံးတန်ဖိုးရဲ့ Index)
```

### `axis` သတ်မှတ်ပြီး တွက်ချက်ခြင်း

```python
print(np.sum(array, axis=0))  # Column တစ်ခုချင်းစီအလိုက် ပေါင်းခြင်း: [7 9 11 13 15]
print(np.sum(array, axis=1))  # Row တစ်ခုချင်းစီအလိုက် ပေါင်းခြင်း: [15 40]
```

---

## ၇။ Filtering

သတ်မှတ်ထားတဲ့ အခြေအနေ (Condition) နဲ့ ကိုက်ညီတဲ့ Element တွေကိုပဲ ဆွဲထုတ်ယူခြင်း ဖြစ်ပါတယ်။

### Boolean Indexing

```python
ages = np.array([[21, 17, 19, 20, 16, 30, 18, 65],
                 [39, 22, 15, 99, 18, 19, 20, 21]])

teenagers = ages[ages < 18]
adults = ages[(ages >= 18) & (ages < 65)]
seniors = ages[ages >= 65]
evens = ages[ages % 2 == 0]
odds = ages[ages % 2 != 0]

print(teenagers)  # [17 16 15]
```

*(မှတ်ချက်: Boolean indexing သုံးလိုက်ရင် မူရင်း 2D shape ပျက်သွားပြီး 1D array အဖြစ် ထွက်လာပါတယ်။)*

### `np.where()` (မူရင်း Shape မပျက်ဘဲ Filter လုပ်ခြင်း)

```python
# np.where(condition, မှန်ရင်ထားမယ့်တန်ဖိုး, မှားရင်အစားထိုးမယ့်တန်ဖိုး)
adults = np.where(ages >= 18, ages, 0)
print(adults)
```

---

## ၈။ Random Numbers

Machine Learning မှာ Data တွေကို Shuffle လုပ်ဖို့နဲ့ Weight တွေကို Random စထားဖို့ အသုံးများပါတယ်။

```python
rng = np.random.default_rng()

# 1 မှ 100 အတွင်း (101 မပါ) Random ကိန်းပြည့် ၃ လုံးထုတ်ခြင်း
print(rng.integers(low=1, high=101, size=3))

# 2D Array (3x2) ပုံစံဖြင့် Random ကိန်းပြည့်များ ထုတ်ခြင်း
print(rng.integers(low=1, high=101, size=(3, 2)))

# Seed ထားခြင်း (Run တိုင်း တူညီတဲ့ Random အဖြေ ပြန်ရအောင် လုပ်ခြင်း)
rng = np.random.default_rng(seed=1)
print(rng.integers(low=1, high=101, size=3))
```

### Floating-point, Shuffle & Choice

```python
# 0.0 မှ 1.0 အတွင်း Random decimal ဂဏန်းများ (uniform distribution)
np.random.seed(seed=1)
print(np.random.uniform(low=-1, high=1, size=(3, 2)))

# Array ထဲက Element တွေကို ရောမွှေခြင်း (Shuffle)
array = np.array([1, 2, 3, 4, 5])
rng.shuffle(array)
print(array)

# Array ထဲကနေ Random ရွေးထုတ်ခြင်း (Choice)
fruits = np.array(['apple', 'orange', 'banana', 'coconut', 'pineapple'])
print(rng.choice(fruits, size=3))
```

---

## 🔗 Reference

* **Source Video:** [Learn NumPy in 1 hour! — Bro Code (YouTube)](https://youtu.be/VXU4LSAQDSc)
* **Channel:** [@BroCodez](https://www.youtube.com/@BroCodez)